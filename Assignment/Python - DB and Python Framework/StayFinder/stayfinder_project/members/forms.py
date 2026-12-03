import os
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Profile

class SignupForm(UserCreationForm):

    email = forms.EmailField(required=True)

    ROLE_CHOICES = [
        ('Owner', 'Owner'),
        ('Tenant', 'Tenant'),
    ]

    role = forms.ChoiceField(
        choices=ROLE_CHOICES,
        required=True,
        label="Select Role"
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'email')

class ForgotPasswordForm(forms.Form):

    email = forms.EmailField(
        label="Registered Email Address"
    )


class OTPVerificationForm(forms.Form):

    otp = forms.CharField(
        min_length=6,
        max_length=6,
        label="Enter 6-Digit OTP"
    )
    
class ProfileForm(forms.ModelForm):

    class Meta:
        model = Profile
        fields = ['full_name', 'phone', 'photo']

    def clean_photo(self):

        photo = self.cleaned_data.get('photo')

        # Skip validation if no new photo is uploaded
        if not photo or not hasattr(photo, 'content_type'):
            return photo

        # Check file extension
        extension = os.path.splitext(photo.name)[1].lower()

        allowed_extensions = ['.jpg', '.jpeg', '.png']

        if extension not in allowed_extensions:
            raise forms.ValidationError(
                'Only JPG, JPEG and PNG files are allowed.'
            )

        # Check file size (maximum 1 MB)
        if photo.size > 1024 * 1024:
            raise forms.ValidationError(
                'Photo size must be 1 MB or less.'
            )

        return photo