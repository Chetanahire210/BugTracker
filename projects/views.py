from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Count

from .models import Project
from bugs.models import Bug


from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Project
from .serializers import ProjectSerializer


# ========================= CREATE PROJECT =========================
@login_required
def create_project(request):
    if request.user.role != 'manager':
        return redirect('dashboard')

    if request.method == 'POST':
        Project.objects.create(
            name=request.POST.get('name'),
            description=request.POST.get('description'),
            created_by=request.user
        )
        return redirect('project_list')

    return render(request, 'projects/create_project.html')


# ========================= PROJECT LIST =========================
@login_required
def project_list(request):
    projects = Project.objects.annotate(
        bug_count=Count('bug')
    )

    # 🔍 SEARCH
    query = request.GET.get('search')
    if query:
        projects = projects.filter(name__icontains=query)

    projects = projects.order_by('-id')

    # 📄 PAGINATION
    paginator = Paginator(projects, 8)
    page_number = request.GET.get('page')
    projects = paginator.get_page(page_number)

    return render(request, 'projects/project_list.html', {
        'projects': projects,
        'query': query
    })


# ========================= PROJECT DETAIL =========================
@login_required
def project_detail(request, project_id):
    project = Project.objects.get(id=project_id)

    # 🔥 ROLE BASED FILTER
    if request.user.role == 'developer':
        bugs = Bug.objects.filter(
            project=project,
            assigned_to=request.user
        )
    else:
        bugs = Bug.objects.filter(project=project)

    return render(request, 'projects/project_detail.html', {
        'project': project,
        'bugs': bugs
    })

@api_view(['GET'])
def project_list_api(request):
    projects = Project.objects.all().order_by('-id')
    serializer = ProjectSerializer(projects, many=True)
    return Response(serializer.data)