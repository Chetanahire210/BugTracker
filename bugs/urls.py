from django.urls import path
from .views import bug_list_api
from .views import bug_detail, create_bug, bug_list, assign_bug, update_status, verify_bug

urlpatterns = [
    path('', bug_list, name='bug_list'),
    path('create/', create_bug, name='create_bug'),
    path('assign-bug/<int:bug_id>/', assign_bug, name='assign_bug'), 
    path('update-status/<int:bug_id>/', update_status, name='update_status'),
    path('bug-detail/<int:bug_id>/', bug_detail, name='bug_detail'),
    path('verify-bug/<int:bug_id>/', verify_bug, name='verify_bug'),
]

urlpatterns += [
    path('api/', bug_list_api, name='bug_list_api'),
]