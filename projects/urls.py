from django.urls import path
from .views import project_list_api
from .views import create_project, project_detail, project_list

urlpatterns = [
    path('', project_list, name='project_list'),
    path('create/', create_project, name='create_project'),
    path('<int:project_id>/', project_detail, name='project_detail'),
]

urlpatterns += [
    path('api/', project_list_api, name='project_list_api'),
]