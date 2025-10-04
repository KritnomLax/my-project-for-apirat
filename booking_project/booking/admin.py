from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, Room, Booking, Equipment

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Role', {'fields': ('role',)}),
    )
    list_display = ('username', 'email', 'first_name', 'last_name', 'role', 'is_staff', 'is_active')

@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ('name', 'room_type', 'capacity', 'floor', 'price_per_hour')
    list_filter = ('room_type', 'has_projector')

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('purpose', 'room', 'user', 'start_time', 'end_time', 'status')
    list_filter = ('status',)


@admin.register(Equipment)
class EquipmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'quantity', 'is_available')
