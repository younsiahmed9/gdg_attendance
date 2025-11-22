from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    ROLE_CHOICES = (
        ('member', 'Member'),
        ('mentor', 'Mentor'),
        ('organizer', 'Organizer'),
    )

    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='member')
    total_points = models.IntegerField(default=0)
    badge = models.CharField(max_length=20, default='None')

    def __str__(self):
        return self.username
