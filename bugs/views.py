from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from django.contrib import messages
from django.core.mail import send_mail
from django.core.paginator import Paginator

from .models import Bug, Comment, Activity
from accounts.models import CustomUser
from projects.models import Project
from notifications.models import Notification

from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Bug
from .serializers import BugSerializer

User = get_user_model()


# ========================= CREATE BUG =========================
@login_required
def create_bug(request):
    projects = Project.objects.all()

    if request.method == "POST":
        bug = Bug.objects.create(
            title=request.POST['title'],
            description=request.POST['description'],
            project=Project.objects.get(id=request.POST['project']),
            created_by=request.user,
            priority=request.POST['priority'],
            screenshot=request.FILES.get('screenshot'),
            tester=CustomUser.objects.filter(role='tester').first()
        )

        Activity.objects.create(
            bug=bug,
            user=request.user,
            action=f"Bug created by {request.user.username}"
        )

        return redirect('dashboard')

    return render(request, 'bugs/create_bug.html', {'projects': projects})


# ========================= BUG LIST =========================
@login_required
def bug_list(request):
    user = request.user

    bugs = Bug.objects.filter(assigned_to=user) if user.role == 'developer' else Bug.objects.all()

    # 🔍 SEARCH
    query = request.GET.get('search')
    if query:
        bugs = bugs.filter(title__icontains=query)

    # 🎯 FILTERS
    status = request.GET.get('status')
    priority = request.GET.get('priority')

    if status:
        bugs = bugs.filter(status=status)

    if priority:
        bugs = bugs.filter(priority=priority)

    bugs = bugs.order_by('-id')

    # 📄 PAGINATION
    paginator = Paginator(bugs, 8)
    page_number = request.GET.get('page')
    bugs = paginator.get_page(page_number)

    return render(request, 'bugs/bug_list.html', {
        'bugs': bugs,
        'query': query
    })


# ========================= ASSIGN BUG =========================
@login_required
def assign_bug(request, bug_id):
    if request.user.role != 'manager':
        return redirect('dashboard')

    bug = Bug.objects.get(id=bug_id)
    developers = User.objects.filter(role='developer')

    if request.method == "POST":
        dev_id = request.POST.get('developer')

        if not dev_id:
            messages.error(request, "Please select a developer")
            return redirect('assign_bug', bug_id=bug_id)

        developer = User.objects.get(id=dev_id)

        bug.assigned_to = developer
        bug.save()

        Notification.objects.create(
            user=developer,
            message=f"You have been assigned bug: {bug.title}"
        )

        Activity.objects.create(
            bug=bug,
            user=request.user,
            action=f"Assigned to {developer.username}"
        )

        # 📧 EMAIL
        send_mail(
            subject=f'🚨 New Bug Assigned: {bug.title}',
            message=f"""
Hello {developer.username},

You have been assigned a new bug.

📌 Title: {bug.title}
📁 Project: {bug.project.name}
⚡ Priority: {bug.priority}
📊 Status: {bug.status}

📝 Description:
{bug.description}

Thanks,
BugTracker Team
""",
            from_email='admin@bugtracker.com',
            recipient_list=[developer.email],
            fail_silently=False,
        )

        messages.success(request, "Bug assigned successfully ✅")
        return redirect('bug_list')

    return render(request, 'bugs/assign_bug.html', {
        'bug': bug,
        'developers': developers
    })


# ========================= UPDATE STATUS =========================
@login_required
def update_status(request, bug_id):
    bug = Bug.objects.get(id=bug_id)

    if request.user.role == 'developer' and bug.assigned_to != request.user:
        return redirect('dashboard')

    if request.method == "POST":
        status = request.POST['status']
        bug.status = status
        bug.save()

        # 🔔 NOTIFICATIONS
        if status.lower() == 'resolved' and bug.tester:
            Notification.objects.create(
                user=bug.tester,
                message=f"✅ Bug resolved: {bug.title}"
            )
        else:
            Notification.objects.create(
                user=bug.created_by,
                message=f"Bug updated: {bug.title}"
            )

        # 📜 ACTIVITY
        Activity.objects.create(
            bug=bug,
            user=request.user,
            action=f"Status changed to {status}"
        )

        # 💬 COMMENT
        comment_text = request.POST.get('comment')
        file = request.FILES.get('file')

        if comment_text or file:
            Comment.objects.create(
                bug=bug,
                user=request.user,
                text=comment_text or "",
                file=file,
                comment_type='resolution'
            )

        # 📧 EMAIL
        try:
            send_mail(
                subject=f'✅ Bug Status Updated: {bug.title}',
                message=f"""
Hello {bug.created_by.username},

Bug status updated.

📌 Title: {bug.title}
📁 Project: {bug.project.name}
👨‍💻 Assigned To: {bug.assigned_to}
📊 Status: {bug.status}
""",
                from_email='admin@bugtracker.com',
                recipient_list=[bug.created_by.email],
                fail_silently=True
            )
        except:
            pass

        return redirect('bug_list')

    return render(request, 'bugs/update_status.html', {'bug': bug})


# ========================= BUG DETAIL =========================
@login_required
def bug_detail(request, bug_id):
    bug = Bug.objects.get(id=bug_id)
    comments = Comment.objects.filter(bug=bug)

    if request.method == "POST":
        Comment.objects.create(
            bug=bug,
            user=request.user,
            text=request.POST['text'],
            comment_type='general'
        )
        return redirect('bug_detail', bug_id=bug.id)

    return render(request, 'bugs/bug_detail.html', {
        'bug': bug,
        'comments': comments
    })


# ========================= VERIFY BUG =========================
@login_required
def verify_bug(request, bug_id):
    bug = Bug.objects.get(id=bug_id)

    if request.user.role != 'tester':
        return redirect('dashboard')

    if bug.status != 'Resolved':
        return redirect('bug_list')

    latest_comment = Comment.objects.filter(
        bug=bug,
        user__role='developer'
    ).order_by('-created_at').first()

    if request.method == 'POST':
        action = request.POST.get('action')

        if action == 'approve':
            bug.status = 'Closed'
            bug.save()

            Activity.objects.create(
                bug=bug,
                user=request.user,
                action="Bug verified and closed"
            )

        elif action == 'reject':
            bug.status = 'Reopened'
            bug.save()

            comment_text = request.POST.get('reject_comment')

            if bug.assigned_to:
                Notification.objects.create(
                    user=bug.assigned_to,
                    message=f"Bug rejected: {bug.title}"
                )

            if comment_text:
                Comment.objects.create(
                    bug=bug,
                    user=request.user,
                    text=comment_text,
                    comment_type='rejection'
                )

            Activity.objects.create(
                bug=bug,
                user=request.user,
                action=f"Bug rejected: {comment_text or 'No comment'}"
            )

        return redirect('bug_list')

    return render(request, 'bugs/verify_bug.html', {
        'bug': bug,
        'latest_comment': latest_comment
    })


@api_view(['GET'])
def bug_list_api(request):
    bugs = Bug.objects.all().order_by('-id')
    serializer = BugSerializer(bugs, many=True)
    return Response(serializer.data)