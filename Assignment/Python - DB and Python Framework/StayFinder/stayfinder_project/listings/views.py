
import json
import razorpay

from django.contrib.auth.decorators import login_required, permission_required
from django.template.loader import render_to_string
from django.core.mail import EmailMultiAlternatives
from django.core.mail import send_mail

from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, JsonResponse
from django.views.decorators.http import require_POST
from django.db.models import Q, Count, Avg, Min, Max
from django.db import connection, reset_queries, transaction
from django.conf import settings

from .models import PG, Locality, Booking
from .forms import VisitRequestForm, PGForm, LocalityForm
from .utils import haversine


def home(request):
    return render(request, 'listings/home.html')


def pg_list(request):
    pgs = PG.objects.all()
    return render(request, 'listings/pg_list.html', {'pgs': pgs})


def pg_detail(request, pk):
    pg = get_object_or_404(PG, pk=pk)

    return render(
        request,
        'listings/pg_detail.html',
        {'pg': pg}
    )


@login_required
@require_POST
def book_pg(request, pk):

    with transaction.atomic():

        pg = get_object_or_404(
            PG.objects.select_for_update(),
            pk=pk
        )

        if pg.available_beds <= 0:
            return JsonResponse({
                'status': 'error',
                'message': 'Sorry, no beds are currently available.'
            }, status=400)

        booking = Booking.objects.create(
            tenant=request.user,
            pg=pg
        )

    return redirect('booking_detail', pk=booking.pk)


@login_required
def booking_detail(request, pk):

    booking = get_object_or_404(
        Booking.objects.select_related('pg', 'pg__locality'),
        pk=pk,
        tenant=request.user
    )

    return render(
        request,
        'listings/booking_detail.html',
        {
            'booking': booking,
            'pg': booking.pg,
            'token_amount': booking.token_amount,
            'status': booking.status
        }
    )


def visit_request(request, pk=None):

    pg = get_object_or_404(PG, pk=pk) if pk else None

    if request.method == 'POST':
        form = VisitRequestForm(request.POST)

        if form.is_valid():
            data = form.cleaned_data

            with open('visit_requests.txt', 'a', encoding='utf-8') as file:
                file.write(
                    f"PG: {pg.name if pg else 'Not specified'}, "
                    f"{data['visitor_name']}, "
                    f"{data['phone']}, "
                    f"{data['email']}, "
                    f"{data['visit_date']}, "
                    f"{data['people_count']}\n"
                )

            context = {
                'visitor_name': data['visitor_name'],
                'visit_date': data['visit_date'],
                'people_count': data['people_count'],
                'pg': pg,
                'pgs': PG.objects.all()[:3],
            }

            html_content = render_to_string(
                'listings/emails/visit_email.html',
                context
            )

            text_content = (
                f"Hello {data['visitor_name']},\n\n"
                f"Your visit request has been received.\n"
                f"PG: {pg.name if pg else 'Not specified'}\n"
                f"Visit Date: {data['visit_date']}\n"
                f"Number of People: {data['people_count']}\n\n"
                f"Thank you for choosing StayNest!"
            )

            email_message = EmailMultiAlternatives(
                subject='Your visit request is received',
                body=text_content,
                from_email=None,
                to=[data['email']],
            )

            email_message.attach_alternative(
                html_content,
                'text/html'
            )

            email_message.send()

            return render(
                request,
                'listings/visit_request.html',
                {
                    'form': VisitRequestForm(),
                    'pg': pg,
                    'thank_you': f"Thank you, {data['visitor_name']}! Your visit request has been received."
                }
            )

    else:
        form = VisitRequestForm()

    return render(
        request,
        'listings/visit_request.html',
        {
            'form': form,
            'pg': pg
        }
    )


@login_required
@permission_required('listings.add_pg', raise_exception=True)
def add_pg(request):

    if request.method == 'POST':
        form = PGForm(request.POST)

        if form.is_valid():
            pg = form.save(commit=False)
            pg.owner = request.user
            pg.save()

            return redirect('pg_list')

    else:
        form = PGForm()

    return render(
        request,
        'listings/add_pg.html',
        {'form': form}
    )


def add_locality(request):

    if request.method == 'POST':
        form = LocalityForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('add_pg')

    else:
        form = LocalityForm()

    return render(
        request,
        'listings/add_locality.html',
        {'form': form}
    )


@login_required
@permission_required('listings.change_pg', raise_exception=True)
def edit_pg(request, pk):

    pg = get_object_or_404(PG, pk=pk)

    if request.method == 'POST':
        form = PGForm(request.POST, instance=pg)

        if form.is_valid():
            form.save()
            return redirect('pg_detail', pk=pg.pk)

    else:
        form = PGForm(instance=pg)

    return render(
        request,
        'listings/edit_pg.html',
        {
            'form': form,
            'pg': pg
        }
    )


@login_required
@permission_required('listings.delete_pg', raise_exception=True)
def delete_pg(request, pk):

    pg = get_object_or_404(PG, pk=pk)

    if request.method == 'POST':
        pg.delete()
        return redirect('pg_list')

    return render(
        request,
        'listings/delete_pg_confirm.html',
        {'pg': pg}
    )


@require_POST
def update_beds(request, pk):

    pg = get_object_or_404(PG, pk=pk)

    try:
        data = json.loads(request.body)
        n = data.get('available_beds')

        if (
            not isinstance(n, int)
            or isinstance(n, bool)
            or n < 0
            or n > 20
        ):
            return JsonResponse(
                {'error': 'Available beds must be an integer from 0 to 20.'},
                status=400
            )

        pg.available_beds = n
        pg.save()

        return JsonResponse({
            'pk': pk,
            'name': pg.name,
            'available_beds': n
        })

    except (json.JSONDecodeError, AttributeError, TypeError):
        return JsonResponse(
            {'error': 'Invalid JSON data.'},
            status=400
        )


# MODULE 14 - TASK 1: PG SEARCH

def pg_search(request):

    q = request.GET.get('q', '')
    gender = request.GET.get('gender', '')
    max_rent = request.GET.get('max_rent', '')

    pgs = PG.objects.select_related('locality').exclude(
        available_beds=0
    )

    if q:
        pgs = pgs.filter(
            Q(name__icontains=q) |
            Q(locality__name__icontains=q)
        )

    if gender:
        pgs = pgs.filter(gender_type=gender)

    if max_rent:
        pgs = pgs.filter(monthly_rent__lte=max_rent)

    return render(
        request,
        'listings/search.html',
        {
            'pgs': pgs,
            'q': q,
            'gender': gender,
            'max_rent': max_rent
        }
    )


# MODULE 14 - TASK 2: PG STATISTICS

def pg_stats(request):

    stats = PG.objects.aggregate(
        total_pgs=Count('id'),
        monthly_rent__avg=Avg('monthly_rent'),
        monthly_rent__min=Min('monthly_rent'),
        monthly_rent__max=Max('monthly_rent')
    )

    localities = Locality.objects.annotate(
        pg_count=Count('pg')
    ).order_by('-pg_count')

    return render(
        request,
        'listings/stats.html',
        {
            'stats': stats,
            'localities': localities
        }
    )


# MODULE 14 - TASK 3: LOCALITY OVERVIEW

def locality_overview(request):

    if settings.DEBUG:
        connection.ensure_connection()
        reset_queries()

    localities = list(
        Locality.objects.prefetch_related('pg_set')
    )

    if settings.DEBUG:
        print(
            "Locality Overview Database Queries:",
            len(connection.queries)
        )

        for query in connection.queries:
            print(query['sql'])

    return render(
        request,
        'listings/locality_overview.html',
        {
            'localities': localities
        }
    )


# MODULE 17 - RAZORPAY ORDER CREATION

@login_required
@require_POST
def create_razorpay_order(request, pk):

    booking = get_object_or_404(
        Booking,
        pk=pk,
        tenant=request.user
    )

    if booking.status == 'paid':
        return JsonResponse({
            'status': 'error',
            'message': 'This booking is already paid.'
        }, status=400)

    if booking.pg.available_beds <= 0:
        return JsonResponse({
            'status': 'error',
            'message': 'No beds are currently available.'
        }, status=400)

    if not settings.RAZORPAY_KEY_ID or not settings.RAZORPAY_KEY_SECRET:
        return JsonResponse({
            'status': 'error',
            'message': 'Razorpay API keys are not configured.'
        }, status=500)

    try:

        client = razorpay.Client(
            auth=(
                settings.RAZORPAY_KEY_ID,
                settings.RAZORPAY_KEY_SECRET
            )
        )

        order = client.order.create({
            'amount': booking.token_amount * 100,
            'currency': 'INR',
            'receipt': f'booking_{booking.pk}'
        })

        booking.razorpay_order_id = order['id']

        booking.save(
            update_fields=['razorpay_order_id']
        )

        return JsonResponse({
            'status': 'success',
            'key_id': settings.RAZORPAY_KEY_ID,
            'order_id': order['id'],
            'amount': booking.token_amount * 100,
            'currency': 'INR',
            'booking_id': booking.pk,
            'name': 'StayNest',
            'description': f'Booking for {booking.pg.name}'
        })

    except Exception as e:

        print("RAZORPAY ORDER ERROR:", repr(e))

        return JsonResponse({
            'status': 'error',
            'message': 'Unable to create Razorpay order. Please try again.'
        }, status=502)


# MODULE 17 - RAZORPAY PAYMENT VERIFICATION

@login_required
@require_POST
def verify_razorpay_payment(request):

    try:

        data = json.loads(request.body)

        booking_id = data.get('booking_id')
        order_id = data.get('razorpay_order_id')
        payment_id = data.get('razorpay_payment_id')
        signature = data.get('razorpay_signature')

        if not all([booking_id, order_id, payment_id, signature]):
            return JsonResponse({
                'status': 'error',
                'message': 'Payment details are incomplete.'
            }, status=400)

        booking = get_object_or_404(
            Booking,
            pk=booking_id,
            tenant=request.user
        )

        if booking.status == 'paid':
            return JsonResponse({
                'status': 'success',
                'message': 'Booking is already paid.'
            })

        if booking.razorpay_order_id != order_id:
            return JsonResponse({
                'status': 'error',
                'message': 'Invalid Razorpay order.'
            }, status=400)

        client = razorpay.Client(
            auth=(
                settings.RAZORPAY_KEY_ID,
                settings.RAZORPAY_KEY_SECRET
            )
        )

        # STEP 1: VERIFY PAYMENT SIGNATURE

        client.utility.verify_payment_signature({
            'razorpay_order_id': order_id,
            'razorpay_payment_id': payment_id,
            'razorpay_signature': signature
        })

        # STEP 2: FETCH PAYMENT DETAILS FROM RAZORPAY

        payment = client.payment.fetch(payment_id)

        if payment.get('order_id') != order_id:
            return JsonResponse({
                'status': 'error',
                'message': 'Payment does not belong to this order.'
            }, status=400)

        if payment.get('status') != 'captured':
            return JsonResponse({
                'status': 'error',
                'message': 'Payment has not been captured yet.'
            }, status=400)

        if payment.get('amount') != booking.token_amount * 100:
            return JsonResponse({
                'status': 'error',
                'message': 'Payment amount does not match booking.'
            }, status=400)

        if payment.get('currency') != 'INR':
            return JsonResponse({
                'status': 'error',
                'message': 'Invalid payment currency.'
            }, status=400)

        # STEP 3: UPDATE BOOKING AND AVAILABLE BEDS

        with transaction.atomic():

            booking = Booking.objects.select_for_update().get(
                pk=booking_id,
                tenant=request.user
            )

            if booking.status == 'paid':
                return JsonResponse({
                    'status': 'success',
                    'message': 'Booking is already paid.'
                })

            pg = PG.objects.select_for_update().get(
                pk=booking.pg_id
            )

            if pg.available_beds <= 0:
                return JsonResponse({
                    'status': 'error',
                    'message': 'No beds are currently available.'
                }, status=400)

            pg.available_beds -= 1

            pg.save(
                update_fields=['available_beds']
            )

            booking.status = 'paid'
            booking.razorpay_payment_id = payment_id

            booking.save(update_fields=[
                'status',
                'razorpay_payment_id'
            ])

        return JsonResponse({
            'status': 'success',
            'message': 'Payment verified successfully.'
        })

    except razorpay.errors.SignatureVerificationError:

        return JsonResponse({
            'status': 'error',
            'message': 'Payment signature verification failed.'
        }, status=400)

    except (json.JSONDecodeError, TypeError, ValueError):

        return JsonResponse({
            'status': 'error',
            'message': 'Invalid payment data.'
        }, status=400)

    except Exception as e:

        print("RAZORPAY PAYMENT VERIFICATION ERROR:", repr(e))

        return JsonResponse({
            'status': 'error',
            'message': 'Unable to verify payment.'
        }, status=500)


# MODULE 18 - NEARBY PG FINDER

def nearby_pgs(request):

    default_lat = 22.997447773552807
    default_lng = 72.60899196621362
    default_radius = 5

    lat = request.GET.get('lat', str(default_lat))
    lng = request.GET.get('lng', str(default_lng))
    radius_km = request.GET.get('radius_km', str(default_radius))

    pgs = []
    error = None

    try:
        user_lat = float(lat)
        user_lng = float(lng)
        radius = float(radius_km)

        if not -90 <= user_lat <= 90:
            raise ValueError

        if not -180 <= user_lng <= 180:
            raise ValueError

        if radius <= 0:
            raise ValueError

        all_pgs = PG.objects.select_related('locality').filter(
            latitude__isnull=False,
            longitude__isnull=False
        )

        nearby_results = []

        for pg in all_pgs:

            distance = haversine(
                user_lat,
                user_lng,
                pg.latitude,
                pg.longitude
            )

            if distance <= radius:
                pg.distance = round(distance, 1)
                nearby_results.append(pg)

        pgs = sorted(
            nearby_results,
            key=lambda pg: pg.distance
        )

    except (ValueError, TypeError):
        error = "Please enter valid latitude, longitude and radius values."

    return render(
        request,
        'listings/nearby.html',
        {
            'pgs': pgs,
            'lat': lat,
            'lng': lng,
            'radius_km': radius_km,
            'error': error
        }
    )
