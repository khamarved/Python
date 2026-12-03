
import random

from django.conf import settings
from django.core.mail import send_mail
from django.contrib.auth import logout, login
from django.contrib.auth.forms import (
    AuthenticationForm,
    SetPasswordForm
)
from django.contrib.auth.models import User, Group
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.shortcuts import render, redirect

from listings.models import PG

from .models import Profile
from .sms import send_sms
from .forms import (
    SignupForm,
    ForgotPasswordForm,
    OTPVerificationForm,
    ProfileForm
)


def signup(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)

        if form.is_valid():
            user = form.save()

            role = form.cleaned_data['role']

            group, created = Group.objects.get_or_create(
                name=role
            )

            user.groups.add(group)

            return redirect('/')

    else:
        form = SignupForm()

    return render(
        request,
        'members/signup.html',
        {'form': form}
    )


def login_view(request):
    next_url = request.GET.get('next', '/')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)

            return redirect(next_url)

    else:
        form = AuthenticationForm()

    return render(
        request,
        'members/login.html',
        {
            'form': form,
            'next': next_url
        }
    )


def logout_view(request):
    logout(request)
    return redirect('/')


def forgot_password(request):
    if request.method == 'POST':
        form = ForgotPasswordForm(request.POST)

        if form.is_valid():
            email = form.cleaned_data['email']

            user = User.objects.filter(email=email).first()

            request.session.pop('otp', None)
            request.session.pop('email', None)
            request.session.pop('tries', None)
            request.session.pop('otp_verified', None)

            if user:
                otp = random.randint(100000, 999999)

                request.session['otp'] = otp
                request.session['email'] = email
                request.session['tries'] = 0

                request.session.set_expiry(
                    settings.OTP_VALIDITY_SECONDS
                )

                verification_link = request.build_absolute_uri(
                    '/members/verify-otp/'
                )

                # Send OTP through email
                send_mail(
                    'StayNest Password Reset OTP',
                    f"Your password reset OTP is: {otp}\n\n"
                    f"Verify your OTP using this link:\n"
                    f"{verification_link}\n\n"
                    f"This OTP is valid for 5 minutes.",
                    None,
                    [email],
                    fail_silently=False,
                )

                # Send OTP through registered phone number
                profile = Profile.objects.filter(user=user).first()

                if profile and profile.phone:
                    send_sms(
                        profile.phone,
                        f"Your StayNest password reset OTP is {otp}. "
                        f"It is valid for 5 minutes."
                    )

            return redirect('/members/verify-otp/')

    else:
        form = ForgotPasswordForm()

    return render(
        request,
        'members/forgot_password.html',
        {'form': form}
    )



def verify_otp(request):
    if 'otp' not in request.session or 'email' not in request.session:
        return redirect('/members/forgot/')

    if request.method == 'POST':
        form = OTPVerificationForm(request.POST)

        if form.is_valid():
            entered_otp = form.cleaned_data['otp']
            saved_otp = request.session.get('otp')

            if entered_otp == str(saved_otp):
                request.session['otp_verified'] = True
                return redirect('/members/reset/')

            else:
                tries = request.session.get('tries', 0) + 1
                request.session['tries'] = tries

                if tries >= 3:
                    request.session.pop('otp', None)
                    request.session.pop('email', None)
                    request.session.pop('tries', None)
                    request.session.pop('otp_verified', None)

                    return redirect('/members/forgot/')

                form.add_error(
                    'otp',
                    f'Invalid OTP. {3 - tries} attempts remaining.'
                )

    else:
        form = OTPVerificationForm()

    return render(
        request,
        'members/verify_otp.html',
        {'form': form}
    )


def reset_password(request):
    if not request.session.get('otp_verified'):
        return redirect('/members/forgot/')

    email = request.session.get('email')
    user = User.objects.filter(email=email).first()

    if not user:
        request.session.flush()
        return redirect('/members/forgot/')

    if request.method == 'POST':
        form = SetPasswordForm(user, request.POST)

        if form.is_valid():
            form.save()
            request.session.flush()

            return redirect('/members/login/')

    else:
        form = SetPasswordForm(user)

    return render(
        request,
        'members/reset_password.html',
        {'form': form}
    )


@login_required
def profile_edit(request):
    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':
        form = ProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():
            form.save()
            return redirect('/members/profile/')

    else:
        form = ProfileForm(instance=profile)

    return render(
        request,
        'members/profile_edit.html',
        {'form': form}
    )


@login_required
def dashboard(request):

    if request.user.groups.filter(name='Owner').exists():

        pgs = PG.objects.filter(
            owner=request.user
        ).select_related('locality')

        total_beds = pgs.aggregate(
            total=Sum('available_beds')
        )['total'] or 0

        return render(
            request,
            'members/owner_dashboard.html',
            {
                'pgs': pgs,
                'total_beds': total_beds
            }
        )

    else:

        pgs = PG.objects.filter(
            available_beds__gt=0
        ).select_related('locality').order_by(
            'monthly_rent'
        )[:5]

        return render(
            request,
            'members/tenant_dashboard.html',
            {
                'pgs': pgs
            }
        )
