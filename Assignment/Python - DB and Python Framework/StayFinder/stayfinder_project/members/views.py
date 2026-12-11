
import random
from datetime import timedelta

from django.conf import settings
from django.core.mail import send_mail
from django.contrib.auth import logout, login
from django.contrib.auth.forms import AuthenticationForm, SetPasswordForm
from django.contrib.auth.models import User, Group
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.shortcuts import render, redirect
from django.utils import timezone

from listings.models import PG, Booking

from .models import Profile
from .sms import send_sms
from .forms import (
    SignupForm,
    ForgotPasswordForm,
    OTPVerificationForm,
    ProfileForm
)


# ---------------- SIGNUP ----------------

def signup(request):

    if request.method == 'POST':
        form = SignupForm(request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            user.email = form.cleaned_data['email']
            user.save()

            role = form.cleaned_data['role']
            group, created = Group.objects.get_or_create(name=role)
            user.groups.add(group)

            Profile.objects.get_or_create(
                user=user,
                defaults={
                    'full_name': user.username,
                    'phone': ''
                }
            )

            return redirect('login')

    else:
        form = SignupForm()

    return render(request, 'members/signup.html', {'form': form})


# ---------------- LOGIN ----------------

def login_view(request):

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')

    else:
        form = AuthenticationForm(request)

    return render(request, 'members/login.html', {'form': form})


# ---------------- LOGOUT ----------------

def logout_view(request):

    logout(request)
    return redirect('home')


# ---------------- FORGOT PASSWORD ----------------

def forgot_password(request):

    if request.method == 'POST':
        form = ForgotPasswordForm(request.POST)

        if form.is_valid():
            email = form.cleaned_data['email']

            try:
                user = User.objects.get(email=email)

                otp = str(random.randint(100000, 999999))

                request.session['reset_user_id'] = user.id
                request.session['reset_otp'] = otp
                request.session['otp_created_at'] = timezone.now().isoformat()
                request.session['otp_attempts'] = 0

                send_mail(
                    subject='StayNest Password Reset OTP',
                    message=f'Your StayNest password reset OTP is {otp}. It is valid for 5 minutes.',
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[user.email],
                    fail_silently=False
                )

                try:
                    profile = Profile.objects.get(user=user)

                    if profile.phone:
                        send_sms(
                            profile.phone,
                            f'Your StayNest password reset OTP is {otp}.'
                        )

                except Profile.DoesNotExist:
                    pass

                return redirect('verify_otp')

            except User.DoesNotExist:
                form.add_error('email', 'No account found with this email address.')

    else:
        form = ForgotPasswordForm()

    return render(request, 'members/forgot_password.html', {'form': form})


# ---------------- VERIFY OTP ----------------

def verify_otp(request):

    user_id = request.session.get('reset_user_id')
    saved_otp = request.session.get('reset_otp')
    created_at = request.session.get('otp_created_at')

    if not user_id or not saved_otp or not created_at:
        return redirect('forgot_password')

    try:
        otp_time = timezone.datetime.fromisoformat(created_at)

        if timezone.now() - otp_time > timedelta(minutes=5):
            request.session.flush()
            return redirect('forgot_password')

    except (ValueError, TypeError):
        request.session.flush()
        return redirect('forgot_password')

    if request.method == 'POST':
        form = OTPVerificationForm(request.POST)

        if form.is_valid():

            attempts = request.session.get('otp_attempts', 0)

            if attempts >= 3:
                request.session.flush()
                return redirect('forgot_password')

            entered_otp = form.cleaned_data['otp']

            if entered_otp == saved_otp:
                request.session['otp_verified'] = True
                return redirect('reset_password')

            request.session['otp_attempts'] = attempts + 1
            form.add_error('otp', 'Invalid OTP. Please try again.')

    else:
        form = OTPVerificationForm()

    return render(request, 'members/verify_otp.html', {'form': form})


# ---------------- RESET PASSWORD ----------------

def reset_password(request):

    user_id = request.session.get('reset_user_id')

    if not user_id or not request.session.get('otp_verified'):
        return redirect('forgot_password')

    try:
        user = User.objects.get(id=user_id)
    except User.DoesNotExist:
        request.session.flush()
        return redirect('forgot_password')

    if request.method == 'POST':
        form = SetPasswordForm(user, request.POST)

        if form.is_valid():
            form.save()
            request.session.flush()
            return redirect('login')

    else:
        form = SetPasswordForm(user)

    return render(request, 'members/reset_password.html', {'form': form})


# ---------------- PROFILE EDIT ----------------

@login_required
def profile_edit(request):

    profile, created = Profile.objects.get_or_create(
        user=request.user,
        defaults={
            'full_name': request.user.username,
            'phone': ''
        }
    )

    if request.method == 'POST':
        form = ProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():
            form.save()
            return redirect('dashboard')

    else:
        form = ProfileForm(instance=profile)

    return render(
        request,
        'members/profile_edit.html',
        {
            'form': form,
            'profile': profile
        }
    )


# ---------------- DASHBOARD ----------------

@login_required
def dashboard(request):

    profile, created = Profile.objects.get_or_create(
        user=request.user,
        defaults={
            'full_name': request.user.username,
            'phone': ''
        }
    )

    if request.user.groups.filter(name='Owner').exists():

        owner_pgs = PG.objects.filter(owner=request.user)

        total_pgs = owner_pgs.count()

        total_beds = owner_pgs.aggregate(
            total=Sum('available_beds')
        )['total'] or 0

        return render(
            request,
            'members/owner_dashboard.html',
            {
                'profile': profile,
                'pgs': owner_pgs,
                'total_pgs': total_pgs,
                'total_beds': total_beds
            }
        )

    else:

        cheapest_pgs = PG.objects.filter(
            available_beds__gt=0
        ).select_related(
            'locality'
        ).order_by(
            'monthly_rent'
        )[:5]

        return render(
            request,
            'members/tenant_dashboard.html',
            {
                'profile': profile,
                'cheapest_pgs': cheapest_pgs
            }
        )


# ---------------- MODULE 20: MY BOOKINGS ----------------

@login_required
def my_bookings(request):

    bookings = Booking.objects.filter(
        tenant=request.user
    ).select_related(
        'pg__locality'
    ).order_by(
        '-created_at'
    )

    return render(
        request,
        'members/my_bookings.html',
        {
            'bookings': bookings
        }
    )
