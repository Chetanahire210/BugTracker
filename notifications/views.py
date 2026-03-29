from django.shortcuts import redirect
from .models import Notification
from django.http import JsonResponse

def mark_notifications_read(request):
    Notification.objects.filter(
        user=request.user,
        is_read=False
    ).update(is_read=True)

    return JsonResponse({'status': 'ok'})