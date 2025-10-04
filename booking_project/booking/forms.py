from django import forms
from .models import Room, Booking


class TailwindModelForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            # Default input styling
            css = 'w-full px-3 py-2 border rounded focus:outline-none focus:ring-2 focus:ring-blue-300'
            if isinstance(field.widget, (forms.Select, forms.SelectMultiple)):
                css = 'w-full px-3 py-2 border rounded bg-white'
            if isinstance(field.widget, forms.CheckboxInput):
                css = 'form-checkbox h-5 w-5 text-blue-600'
            existing = field.widget.attrs.get('class', '')
            field.widget.attrs['class'] = (existing + ' ' + css).strip()


class RoomForm(TailwindModelForm):
    class Meta:
        model = Room
        fields = ['name', 'capacity', 'location', 'details', 'image', 'room_type', 'has_projector', 'floor', 'price_per_hour']
        widgets = {
            'details': forms.Textarea(attrs={'rows': 3}),
        }

    remove_image = forms.BooleanField(required=False, initial=False, label='Remove existing image')


class BookingForm(TailwindModelForm):
    class Meta:
        model = Booking
        # user handled in view
        fields = ['purpose', 'room', 'start_time', 'end_time', 'image', 'status', 'is_public', 'notes']
        widgets = {
            'start_time': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'end_time': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'notes': forms.Textarea(attrs={'rows': 2}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Accept HTML5 datetime-local format
        if 'start_time' in self.fields:
            self.fields['start_time'].input_formats = ['%Y-%m-%dT%H:%M']
        if 'end_time' in self.fields:
            self.fields['end_time'].input_formats = ['%Y-%m-%dT%H:%M']

    remove_image = forms.BooleanField(required=False, initial=False, label='Remove existing image')
