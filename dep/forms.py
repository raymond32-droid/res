from django import forms
from .models import Booking
from django.utils import timezone

class BookingSessionForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['booking_date', 'booking_time', 'guest_count', 'special_request']
        widgets = {
            'booking_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'booking_time': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'guest_count': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'special_request': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

    def clean_booking_date(self):
        booking_date = self.cleaned_data.get('booking_date')
        if booking_date < timezone.now().date():
            raise forms.ValidationError("لا يمكن حجز موعد في الماضي")
        return booking_date
