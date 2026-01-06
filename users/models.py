from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = [
        ('member', 'Member'),
        ('caregiver', 'Caregiver'),
        ('partner', 'Partner'),
        ('volunteer', 'Volunteer'),
        ('rider', 'Rider'),
        ('donor', 'Donor'),
        ('admin', 'Admin'),
        ('reassessment', 'Reassessment Staff'),
    ]

    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
