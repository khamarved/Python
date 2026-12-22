from .models import Service
from django import forms
from django.utils import timezone
from .models import Booking



class BookingForm(forms.ModelForm):

    date = forms.DateField(
        input_formats=['%Y-%m-%d'],
        widget=forms.DateInput(attrs={
            'type': 'date',
            'class': 'form-control'
        })
    )

    class Meta:
        model = Booking
        fields = [
            'name',
            'phone',
            'service',
            'date',
            'quantity',
            'home_visit',
        ]

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')

        import re
        if not re.fullmatch(r'[6-9][0-9]{9}', phone):
            raise forms.ValidationError(
                "Enter a 10-digit mobile number starting with 6, 7, 8 or 9."
            )

        return phone

    def clean_date(self):
        date = self.cleaned_data.get('date')

        if date < timezone.localdate():
            raise forms.ValidationError(
                "Appointment date cannot be in the past."
            )

        return date

    def clean_quantity(self):
        quantity = self.cleaned_data.get('quantity')
        service = self.cleaned_data.get('service')

        if service and quantity:
            max_quantity = service.service_type.max_quantity

            if quantity < 1 or quantity > max_quantity:
                raise forms.ValidationError(
                    f"Quantity must be 1 to {max_quantity} for {service.service_type.name}."
                )

        return quantity

    def clean(self):
        cleaned_data = super().clean()

        service = cleaned_data.get('service')
        home_visit = cleaned_data.get('home_visit', False)

        if service and home_visit:
            from rules.checks import BookingRejected, check_booking

            try:
                check_booking(
                    service.service_type.type_no,
                    cleaned_data.get('quantity'),
                    home_visit
                )
            except BookingRejected as error:
                self.add_error('home_visit', str(error))

        return cleaned_data


class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = ['code', 'name', 'service_type']
