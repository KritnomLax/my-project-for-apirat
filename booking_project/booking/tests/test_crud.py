from django.test import TestCase, Client
from django.urls import reverse
from django.core.files.uploadedfile import SimpleUploadedFile
from booking.models import Room, Booking, CustomUser
import io
from PIL import Image
from django.utils import timezone


class CrudImageTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = CustomUser.objects.create_user(username='tester', password='pass')

    def make_image_file(self, name='test.png'):
        buf = io.BytesIO()
        img = Image.new('RGB', (1, 1), color=(255, 255, 255))
        img.save(buf, format='PNG')
        buf.seek(0)
        return SimpleUploadedFile(name, buf.read(), content_type='image/png')

    def test_room_create_update_delete_with_image(self):
        self.client.force_login(self.user)
        # create room with an image
        img = self.make_image_file('test.png')
        resp = self.client.post(reverse('room_create'), {
            'name': 'Room A',
            'capacity': 10,
            'location': '1st floor',
            'details': 'Nice room',
            'image': img,
            'room_type': 'MEETING',
            'floor': 1,
            'price_per_hour': '0.00',
        }, follow=True)
        self.assertEqual(resp.status_code, 200)
        room = Room.objects.get(name='Room A')
        self.assertTrue(room.image)

        # update: remove image using remove_image checkbox
        resp = self.client.post(reverse('room_update', args=[room.pk]), {
            'name': 'Room A',
            'capacity': 10,
            'location': '1st floor',
            'details': 'Nice room',
            'room_type': 'MEETING',
            'floor': 1,
            'price_per_hour': '0.00',
            'remove_image': 'on',
        }, follow=True)
        self.assertEqual(resp.status_code, 200)
        room.refresh_from_db()
        self.assertFalse(room.image)

        # delete
        resp = self.client.post(reverse('room_delete', args=[room.pk]), follow=True)
        self.assertEqual(resp.status_code, 200)
        self.assertFalse(Room.objects.filter(pk=room.pk).exists())

    def test_booking_create_update_delete_with_image(self):
        self.client.force_login(self.user)
        room = Room.objects.create(name='B', capacity=5, location='2F', details='d')
        # create booking with image
        img = self.make_image_file('booking.png')
        start = (timezone.now() + timezone.timedelta(hours=1)).strftime('%Y-%m-%dT%H:%M')
        end = (timezone.now() + timezone.timedelta(hours=2)).strftime('%Y-%m-%dT%H:%M')
        resp = self.client.post(reverse('booking_create'), {
            'purpose': 'Meeting',
            'start_time': start,
            'end_time': end,
            'room': room.pk,
            'image': img,
            'status': 'PENDING',
            'is_public': 'on',
            'notes': '',
        }, follow=True)
        self.assertEqual(resp.status_code, 200)
        booking = Booking.objects.get(purpose='Meeting')
        self.assertTrue(booking.image)

        # update: remove image
        resp = self.client.post(reverse('booking_update', args=[booking.pk]), {
            'purpose': 'Meeting',
            'start_time': start,
            'end_time': end,
            'room': room.pk,
            'status': 'PENDING',
            'is_public': 'on',
            'notes': '',
            'remove_image': 'on',
        }, follow=True)
        self.assertEqual(resp.status_code, 200)
        booking.refresh_from_db()
        self.assertFalse(booking.image)

        # delete
        resp = self.client.post(reverse('booking_delete', args=[booking.pk]), follow=True)
        self.assertEqual(resp.status_code, 200)
        self.assertFalse(Booking.objects.filter(pk=booking.pk).exists())
