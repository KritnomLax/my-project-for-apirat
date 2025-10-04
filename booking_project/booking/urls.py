from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    # ChartJS stats
    path('booking-stats/', views.booking_stats, name='booking_stats'),
    path('api/booking-stats/', views.api_booking_stats, name='api_booking_stats'),
    path('api/bookings-per-room/', views.api_bookings_per_room, name='api_bookings_per_room'),

    path('rooms/', views.RoomListView.as_view(), name='room_list'),
    path('rooms/new/', views.RoomCreateView.as_view(), name='room_create'),
    path('rooms/<int:pk>/', views.RoomDetailView.as_view(), name='room_detail'),
    path('rooms/<int:pk>/edit/', views.RoomUpdateView.as_view(), name='room_update'),
    path('rooms/<int:pk>/delete/', views.RoomDeleteView.as_view(), name='room_delete'),

    path('bookings/', views.BookingListView.as_view(), name='booking_list'),
    path('bookings/new/', views.BookingCreateView.as_view(), name='booking_create'),
    path('bookings/<int:pk>/', views.BookingDetailView.as_view(), name='booking_detail'),
    path('bookings/<int:pk>/edit/', views.BookingUpdateView.as_view(), name='booking_update'),
    path('bookings/<int:pk>/delete/', views.BookingDeleteView.as_view(), name='booking_delete'),
]
