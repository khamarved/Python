
import json
from django.contrib.auth.decorators import login_required, permission_required
from django.template.loader import render_to_string
from django.core.mail import EmailMultiAlternatives
from django.core.mail import send_mail

from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, JsonResponse
from django.views.decorators.http import require_POST
from django.db.models import Q, Count, Avg, Min, Max
from django.db import connection, reset_queries
from django.conf import settings

from .models import PG, Locality
from .forms import VisitRequestForm, PGForm, LocalityForm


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


def visit_request(request):

    if request.method == 'POST':
        form = VisitRequestForm(request.POST)

        if form.is_valid():
            data = form.cleaned_data

            with open('visit_requests.txt', 'a', encoding='utf-8') as file:
                file.write(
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
                'pgs': PG.objects.all()[:3],
            }

            html_content = render_to_string(
                'listings/emails/visit_email.html',
                context
            )

            text_content = (
                f"Hello {data['visitor_name']},\n\n"
                f"Your visit request has been received.\n"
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
                    'thank_you': f"Thank you, {data['visitor_name']}! Your visit request has been received."
                }
            )

    else:
        form = VisitRequestForm()

    return render(
        request,
        'listings/visit_request.html',
        {'form': form}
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