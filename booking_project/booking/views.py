from django.shortcuts import render
from django.urls import reverse, reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Room, Booking
from .forms import RoomForm, BookingForm


def home(request):
    context = {
        'room_count': Room.objects.count(),
        'booking_count': Booking.objects.count(),
    }
    return render(request, 'booking/home.html', context)


# ChartJS: สถิติ booking
from django.http import JsonResponse
from django.db.models.functions import TruncDate
from django.db.models import Count
from datetime import timedelta, date

def booking_stats(request):
    return render(request, 'booking/booking_stats.html')

def api_booking_stats(request):
    today = date.today()
    days = [today - timedelta(days=i) for i in range(6, -1, -1)]
    labels = [d.strftime('%Y-%m-%d') for d in days]
    counts = []
    for d in days:
        count = Booking.objects.filter(start_time__date=d).count()
        counts.append(count)
    return JsonResponse({'labels': labels, 'counts': counts})


def api_bookings_per_room(request):
    from django.db.models import Count
    qs = Booking.objects.values('room__name').annotate(count=Count('id')).order_by('-count')
    labels = [r['room__name'] for r in qs]
    counts = [r['count'] for r in qs]
    return JsonResponse({'labels': labels, 'counts': counts})


class RoomListView(ListView):
    model = Room
    context_object_name = 'rooms'
    template_name = 'booking/room_list.html'


class RoomDetailView(DetailView):
    model = Room
    template_name = 'booking/room_detail.html'


class RoomCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Room
    form_class = RoomForm
    template_name = 'booking/room_form.html'
    success_message = 'Room created successfully.'

    def get_success_url(self):
        return reverse('room_detail', args=[self.object.pk])


class RoomUpdateView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Room
    form_class = RoomForm
    template_name = 'booking/room_form.html'
    success_message = 'Room updated successfully.'

    def get_success_url(self):
        return reverse('room_detail', args=[self.get_object().pk])

    def form_valid(self, form):
        # Handle remove image
        if form.cleaned_data.get('remove_image'):
            # delete the file from storage if it exists
            try:
                if form.instance.image:
                    form.instance.image.delete(save=False)
            except Exception:
                pass
            # ensure the form will save the image as None
            form.instance.image = None
        return super().form_valid(form)


class RoomDeleteView(LoginRequiredMixin, SuccessMessageMixin, DeleteView):
    model = Room
    template_name = 'booking/room_confirm_delete.html'
    success_url = reverse_lazy('room_list')


class BookingListView(ListView):
    model = Booking
    context_object_name = 'bookings'
    template_name = 'booking/booking_list.html'


class BookingDetailView(DetailView):
    model = Booking
    template_name = 'booking/booking_detail.html'


class BookingCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Booking
    form_class = BookingForm
    template_name = 'booking/booking_form.html'
    success_message = 'Booking created successfully.'

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('booking_detail', args=[self.object.pk])


class BookingUpdateView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Booking
    form_class = BookingForm
    template_name = 'booking/booking_form.html'
    success_message = 'Booking updated successfully.'

    def get_success_url(self):
        return reverse('booking_detail', args=[self.get_object().pk])

    def form_valid(self, form):
        if form.cleaned_data.get('remove_image'):
            try:
                if form.instance.image:
                    form.instance.image.delete(save=False)
            except Exception:
                pass
            form.instance.image = None
        return super().form_valid(form)


class BookingDeleteView(LoginRequiredMixin, SuccessMessageMixin, DeleteView):
    model = Booking
    template_name = 'booking/booking_confirm_delete.html'
    success_url = reverse_lazy('booking_list')
