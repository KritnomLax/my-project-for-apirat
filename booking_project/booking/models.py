from django.db import models
from decimal import Decimal
from django.contrib.auth.models import AbstractUser
from django.conf import settings

class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('USER', 'User'),
        ('ADMIN', 'Admin'),
    )
    role = models.CharField(max_length=5, choices=ROLE_CHOICES, default='USER')

class Room(models.Model):

    name = models.CharField(max_length=100, unique=True)
    capacity = models.IntegerField()
    location = models.CharField(max_length=200, blank=True)
    details = models.TextField(blank=True)
    image = models.ImageField(upload_to='room_images/', blank=True, null=True)
    # Additional fields for variety
    ROOM_TYPE_CHOICES = (
        ('MEETING', 'Meeting'),
        ('LECTURE', 'Lecture'),
        ('CONFERENCE', 'Conference'),
    )
    room_type = models.CharField(max_length=20, choices=ROOM_TYPE_CHOICES, default='MEETING')
    has_projector = models.BooleanField(default=False)
    floor = models.IntegerField(default=1)
    price_per_hour = models.DecimalField(max_digits=8, decimal_places=2, default=Decimal('0.00'))

    def __str__(self):
        return self.name

class Booking(models.Model):

    purpose = models.CharField(max_length=200)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='booking_images/', blank=True, null=True)
    # Extra fields
    STATUS_CHOICES = (
        ('PENDING', 'Pending'),
        ('CONFIRMED', 'Confirmed'),
        ('CANCELLED', 'Cancelled'),
    )
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='PENDING')
    is_public = models.BooleanField(default=True)
    notes = models.TextField(blank=True)
    # เพิ่มการจองอุปกรณ์ (optional)
    equipment = models.ForeignKey('Equipment', on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.room.name} booked by {self.user.username}"


# ตารางใหม่: อุปกรณ์ (Equipment)
class Equipment(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    quantity = models.PositiveIntegerField(default=1)
    location = models.CharField(max_length=200, blank=True)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.name
