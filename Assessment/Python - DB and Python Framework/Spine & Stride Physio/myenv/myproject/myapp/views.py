import json
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.shortcuts import get_object_or_404
from .models import Service
from django.contrib.auth.decorators import login_required, permission_required
from django.db.models import Count, Sum, Avg
from .models import ServiceType
from django.db.models import Q
from .models import Booking
from .forms import BookingForm, ServiceForm
from rules.pricing import amount
from django.shortcuts import render, redirect
# Create your views here.
def home(request):
    return render(request, "home.html")

def index(request):
    return render(request, "index.html")

def base(request):
    return render(request, "base.html")

def department_details(request):
    return render(request, "department_details.html")

def faq(request):
    return render(request, "faq.html")

def gallery(request):
    return render(request, "gallery.html")

def privacy(request):
    return render(request, "privacy.html")

def service_details(request):
    return render(request, "service_details.html")

def services(request):
    service_list = Service.objects.select_related('service_type').all().order_by('code')
    return render(request, "services.html", {
        "service_list": service_list
    })
def starter_page(request):
    return render(request, "starter_page.html")

def terms(request):
    return render(request, "terms.html")

def book(request):
    if request.method == "POST":
        form = BookingForm(request.POST)

        if form.is_valid():
            booking = form.save(commit=False)

            booking.amount = amount(
                booking.service.service_type.type_no,
                booking.quantity,
                booking.home_visit
            )

            booking.save()

            return render(request, "book.html", {
                "form": BookingForm(),
                "booking": booking
            })

        else:
            print("BOOKING FORM ERRORS:", form.errors)

    else:
        form = BookingForm()

    return render(request, "book.html", {"form": form})
def search(request):
    query = request.GET.get('q', '')
    bookings = Booking.objects.select_related(
        'service'
    ).filter(
        Q(name__icontains=query) |
        Q(phone__icontains=query) |
        Q(service__name__icontains=query)
    ).order_by('-created') if query else Booking.objects.none()

    return render(request, 'search.html', {
        'bookings': bookings,
        'query': query
    })

def stats(request):
    service_types = ServiceType.objects.annotate(
        total_bookings=Count(
            'services__bookings',
            filter=Q(services__bookings__status__in=['Booked', 'Done'])
        ),
        total_amount=Sum(
            'services__bookings__amount',
            filter=Q(services__bookings__status__in=['Booked', 'Done'])
        )
    )
    summary = Booking.objects.filter(
        status__in=['Booked', 'Done']
    ).aggregate(
        total=Sum('amount'),
        average=Avg('amount')
    )

    return render(request, 'stats.html', {
        'service_types': service_types,
        'summary': summary
    })

def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect('home')
    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {'form': form})

def user_logout(request):
    logout(request)
    return redirect('home')

@login_required
@permission_required('myapp.add_service', raise_exception=True)
def service_add(request):
    if request.method == 'POST':
        form = ServiceForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('services')
    else:
        form = ServiceForm()

    return render(request, 'service_form.html', {'form': form})

@login_required
@permission_required('myapp.change_service', raise_exception=True)
def service_edit(request, pk):
    service = get_object_or_404(Service, pk=pk)

    if request.method == 'POST':
        form = ServiceForm(request.POST, instance=service)
        if form.is_valid():
            form.save()
            return redirect('services')
    else:
        form = ServiceForm(instance=service)

    return render(request, 'service_form.html', {'form': form})

@login_required
@permission_required('myapp.delete_service', raise_exception=True)
def service_delete(request, pk):
    service = get_object_or_404(Service, pk=pk)

    if request.method == 'POST':
        service.delete()
        return redirect('services')

    return render(request, 'service_confirm_delete.html', {
        'service': service
    })

@login_required(login_url='/login/')
def staff(request):
    bookings = Booking.objects.select_related(
        'service'
    ).all().order_by('-created')

    return render(request, 'staff.html', {
        'bookings': bookings
    })

@login_required
@require_POST
def update_booking_status(request, pk):
    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)

    new_status = data.get('status')

    if new_status not in ['Booked', 'Done', 'Cancelled']:
        return JsonResponse(
            {'error': 'Unknown status'},
            status=400
        )

    booking = get_object_or_404(Booking, pk=pk)
    booking.status = new_status
    booking.save(update_fields=['status'])

    return JsonResponse({
        'id': booking.id,
        'status': booking.status,
        'amount': str(booking.amount)
    })

def user_signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'signup.html', {'form': form})