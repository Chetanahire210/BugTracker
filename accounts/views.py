from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from bugs.models import Bug


def user_login(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('dashboard')

        return render(request, 'accounts/login.html', {
            'error': 'Invalid credentials'
        })

    return render(request, 'accounts/login.html')


@login_required
def dashboard(request):
    user = request.user

    # 🔥 ROLE BASED DATA
    bugs = Bug.objects.filter(assigned_to=user) if user.role == 'developer' else Bug.objects.all()

    # 📊 COUNTS
    total = bugs.count()
    open_bugs = bugs.filter(status='Open').count()
    in_progress = bugs.filter(status='In Progress').count()

    # 🔥 Removed duplicate logic
    closed_status = 'Resolved' if user.role == 'developer' else 'Closed'
    closed = bugs.filter(status=closed_status).count()

    # 🎯 PRIORITY COUNTS
    low = bugs.filter(priority='Low').count()
    medium = bugs.filter(priority='Medium').count()
    high = bugs.filter(priority='High').count()

    context = {
        'total': total,
        'open': open_bugs,
        'in_progress': in_progress,
        'closed': closed,
        'low': low,
        'medium': medium,
        'high': high,
    }

    return render(request, 'accounts/dashboard.html', context)


def user_logout(request):
    logout(request)
    return redirect('login')