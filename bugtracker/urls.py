from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.shortcuts import redirect

def home_redirect(request):
    return redirect('login')

urlpatterns = [
    path('', home_redirect, name='home'), 
    path('admin/', admin.site.urls),

    # ✅ Accounts (login, dashboard, logout)
    path('', include('accounts.urls')),

    # ✅ Apps
    path('projects/', include('projects.urls')),
    path('bugs/', include('bugs.urls')),
    path('notifications/', include('notifications.urls')),
]

# ✅ Media files (for images)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

