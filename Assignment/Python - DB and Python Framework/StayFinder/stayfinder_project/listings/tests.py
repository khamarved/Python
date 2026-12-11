
import json
from unittest.mock import patch

from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.urls import reverse

from listings.models import PG, Locality, Booking


class RazorpayPaymentTest(TestCase):

    def setUp(self):
        self.client = Client()

        self.user = User.objects.create_user(
            username='payment_tenant',
            password='testpassword123'
        )

        self.locality = Locality.objects.create(
            name='Test Locality',
            city='Ahmedabad'
        )

        self.pg = PG.objects.create(
            name='Payment Test PG',
            locality=self.locality,
            monthly_rent=5000,
            gender_type='Boys',
            available_beds=5
        )

        self.booking = Booking.objects.create(
            tenant=self.user,
            pg=self.pg,
            token_amount=1000,
            status='pending',
            razorpay_order_id='order_test123'
        )

        self.client.login(
            username='payment_tenant',
            password='testpassword123'
        )

    @patch('listings.views.razorpay.Client')
    def test_successful_payment_reduces_bed_once(self, mock_client):

        mock_razorpay = mock_client.return_value

        mock_razorpay.utility.verify_payment_signature.return_value = None

        mock_razorpay.payment.fetch.return_value = {
            'order_id': 'order_test123',
            'status': 'captured',
            'amount': 100000,
            'currency': 'INR'
        }

        url = reverse('verify_razorpay_payment')

        payment_data = {
            'booking_id': self.booking.id,
            'razorpay_order_id': 'order_test123',
            'razorpay_payment_id': 'pay_test123',
            'razorpay_signature': 'test_signature'
        }

        response = self.client.post(
            url,
            data=json.dumps(payment_data),
            content_type='application/json'
        )

        self.assertEqual(response.status_code, 200)

        self.booking.refresh_from_db()
        self.pg.refresh_from_db()

        self.assertEqual(self.booking.status, 'paid')
        self.assertEqual(self.pg.available_beds, 4)

        # Verify the same booking again.
        response = self.client.post(
            url,
            data=json.dumps(payment_data),
            content_type='application/json'
        )

        self.assertEqual(response.status_code, 200)

        self.booking.refresh_from_db()
        self.pg.refresh_from_db()

        # Beds must not decrease again.
        self.assertEqual(self.booking.status, 'paid')
        self.assertEqual(self.pg.available_beds, 4)
