
from django.core.mail import get_connection, EmailMultiAlternatives
from listings.models import PG


def send_digest(recipients):

    pgs = PG.objects.select_related('locality').order_by('-id')[:3]

    subject = "StayNest - Latest PG Listings"

    if pgs:
        text_content = "Here are the latest PG listings:\n\n"
        html_content = "<h2>Latest PG Listings</h2><ul>"

        for pg in pgs:
            text_content += (
                f"{pg.name} - {pg.locality} - "
                f"Rs. {pg.monthly_rent}/month\n"
            )

            html_content += (
                f"<li><b>{pg.name}</b><br>"
                f"Locality: {pg.locality}<br>"
                f"Rent: Rs. {pg.monthly_rent}/month</li><br>"
            )

        html_content += "</ul>"

    else:
        text_content = "No PG listings are available currently."
        html_content = "<p>No PG listings are available currently.</p>"

    connection = get_connection()
    connection.open()

    try:
        for recipient in recipients:
            email = EmailMultiAlternatives(
                subject,
                text_content,
                None,
                [recipient],
                connection=connection
            )

            email.attach_alternative(html_content, "text/html")
            email.send()

    finally:
        connection.close()

    print("Newsletter digest process completed.")
