import os
import io
import sys
from PIL import Image

# Ensure project root is on sys.path so 'config' module is importable
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
import django
django.setup()

from django.conf import settings
from django.test import Client
from django.contrib.auth import get_user_model
from django.urls import reverse
from django.core.files.uploadedfile import SimpleUploadedFile
from booking.models import Room, Booking
from django.utils import timezone

User = get_user_model()
user, created = User.objects.get_or_create(username='walkthrough_admin')
user.set_password('adminpass')
user.is_superuser = True
user.is_staff = True
user.email = 'admin@example.com'
user.save()
print('User ready', user.username)

c = Client()
c.force_login(user)
print('Logged in as', user.username)


def make_img(name='img.png'):
    buf = io.BytesIO()
    Image.new('RGB', (16, 16), (255, 0, 128)).save(buf, format='PNG')
    buf.seek(0)
    return SimpleUploadedFile(name, buf.read(), content_type='image/png')

# Create Room
img = make_img('room_walk.png')
resp = c.post(reverse('room_create'), {
    'name': 'WalkRoom',
    'capacity': 12,
    'location': 'Walk L',
    'details': 'detail',
    'image': img,
    'room_type': 'MEETING',
    'floor': 2,
    'price_per_hour': '100.00',
}, follow=True)
print('Create room status', resp.status_code)

try:
    r = Room.objects.get(name='WalkRoom')
    print('Room created id', r.pk, 'image', r.image.name)
    print('Image exists on disk?', os.path.exists(os.path.join(settings.MEDIA_ROOT, r.image.name)))
except Exception as e:
    print('Room not found:', e)

# Update room to remove image
resp = c.post(reverse('room_update', args=[r.pk]), {
    'name': 'WalkRoom',
    'capacity': 12,
    'location': 'Walk L',
    'details': 'detail',
    'room_type': 'MEETING',
    'floor': 2,
    'price_per_hour': '100.00',
    'remove_image': 'on',
}, follow=True)
print('Update room (remove image) status', resp.status_code)
r.refresh_from_db()
print('After update image field:', bool(r.image))

# Create Booking for room
img2 = make_img('booking_walk.png')
start = (timezone.now() + timezone.timedelta(hours=1)).strftime('%Y-%m-%dT%H:%M')
end = (timezone.now() + timezone.timedelta(hours=2)).strftime('%Y-%m-%dT%H:%M')
resp = c.post(reverse('booking_create'), {
    'purpose': 'Walk Meeting',
    'start_time': start,
    'end_time': end,
    'room': r.pk,
    'image': img2,
    'status': 'PENDING',
    'is_public': 'on',
    'notes': '',
}, follow=True)
print('Create booking status', resp.status_code)

try:
    b = Booking.objects.get(purpose='Walk Meeting')
    print('Booking created id', b.pk, 'image', b.image.name)
    print('Booking image exists?', os.path.exists(os.path.join(settings.MEDIA_ROOT, b.image.name)))
except Exception as e:
    print('Booking not found', e)

# Update booking remove image
resp = c.post(reverse('booking_update', args=[b.pk]), {
    'purpose': 'Walk Meeting',
    'start_time': start,
    'end_time': end,
    'room': r.pk,
    'status': 'PENDING',
    'is_public': 'on',
    'notes': '',
    'remove_image': 'on',
}, follow=True)
print('Update booking (remove image) status', resp.status_code)
b.refresh_from_db()
print('After update booking image field:', bool(b.image))

# Delete booking
resp = c.post(reverse('booking_delete', args=[b.pk]), follow=True)
print('Delete booking status', resp.status_code, 'exists after?', Booking.objects.filter(pk=b.pk).exists())

# Delete room
resp = c.post(reverse('room_delete', args=[r.pk]), follow=True)
print('Delete room status', resp.status_code, 'exists after?', Room.objects.filter(pk=r.pk).exists())
