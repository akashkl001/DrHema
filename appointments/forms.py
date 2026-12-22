from django import forms
from django.core.validators import MinValueValidator, MaxValueValidator
from .models import Appointment


class AppointmentForm(forms.ModelForm):

    appointment_time = forms.TimeField(
        widget=forms.Select(
            attrs={
                'class': 'form-control',
                'id': 'appointment_time'
            }
        )
    )

    class Meta:
        model = Appointment

        fields = [
            'full_name',
            'age',
            'phone',
            'email',
            'service',
            'appointment_date',
            'appointment_time',
            'message'
        ]

        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your full name'
            }),

            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter phone number'
            }),

            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter email address'
            }),

            'service': forms.Select(attrs={
                'class': 'form-control'
            }),

            'appointment_date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-control',
                'id': 'appointment_date'
            }),

            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Briefly describe your consultation request',
                'rows': 4
            })
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['age'].required = True
        self.fields['age'].validators += [MinValueValidator(1), MaxValueValidator(120)]

        self.fields['appointment_time'].widget.choices = [
            ('', 'Select a date first')
        ]