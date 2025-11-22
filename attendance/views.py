from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required
from .models import Attendance
from events.models import Event

@login_required
def mark_attendance(request, event_id):
    event = Event.objects.get(id=event_id)
    user = request.user

    # Prevent double attendance
    if Attendance.objects.filter(user=user, event=event).exists():
        return redirect('dashboard')

    Attendance.objects.create(user=user, event=event)

    # Add points
    user.total_points += event.points

    # Badge logic
    if user.total_points >= 100:
        user.badge = "Diamond"
    elif user.total_points >= 60:
        user.badge = "Gold"
    elif user.total_points >= 30:
        user.badge = "Silver"
    elif user.total_points >= 10:
        user.badge = "Bronze"

    user.save()

    return redirect('dashboard')
