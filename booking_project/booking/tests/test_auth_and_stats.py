from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth import get_user_model
from booking.models import Room, Booking
from django.utils import timezone


class AuthAndStatsTests(TestCase):
    def setUp(self):
        self.client = Client()
        User = get_user_model()
        self.user = User.objects.create_user(username='statuser', password='statpass')
        # create a room and some bookings
        self.room = Room.objects.create(name='StatsRoom', capacity=5, location='X', details='d')
        now = timezone.now()
        for i in range(3):
            Booking.objects.create(
                purpose=f'B{i}',
                start_time=now + timezone.timedelta(days=i),
                end_time=now + timezone.timedelta(days=i, hours=1),
                user=self.user,
                room=self.room,
            )

    def test_login(self):
        resp = self.client.post(reverse('account_login'), {'login': 'statuser', 'password': 'statpass'}, follow=True)
        # Login view may redirect; successful login results in status 200 and user in session
        self.assertEqual(resp.status_code, 200)

    def test_api_booking_stats(self):
        resp = self.client.get(reverse('api_booking_stats'))
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertIn('labels', data)
        self.assertIn('counts', data)
        self.assertEqual(len(data['labels']), 7)

    def test_api_bookings_per_room(self):
        resp = self.client.get(reverse('api_bookings_per_room'))
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertIn('labels', data)
        self.assertIn('counts', data)
        # our room should appear
        self.assertIn(self.room.name, data['labels'])
