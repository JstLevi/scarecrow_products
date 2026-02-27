from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from .models import Product


class ProductAPITest(TestCase):

    def setUp(self):
        self.client = APIClient()
        self.valid_payload = {
            "name": "SCARECROW Smartwatch",
            "description": "A premium smartwatch by SCARECROW.",
            "price": "1999.99",
            "stock": 50,
            "category": "electronics",
            "rating": 4.5,
        }

    # ── Test 1: Create product (POST → 201) ────────────────────────────────────
    def test_create_product_returns_201(self):
        url = reverse('product-list', kwargs={'version': 'v1'})
        response = self.client.post(url, self.valid_payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['name'], "SCARECROW Smartwatch")

    # ── Test 2: List products (GET → 200) ──────────────────────────────────────
    def test_list_products_returns_200(self):
        url = reverse('product-list', kwargs={'version': 'v1'})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    # ── Test 3: Validation — negative price → 400 ──────────────────────────────
    def test_negative_price_returns_400(self):
        url = reverse('product-list', kwargs={'version': 'v1'})
        bad_payload = {**self.valid_payload, "price": "-500"}
        response = self.client.post(url, bad_payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('price', response.data)

    # ── Test 4: Validation — rating out of range → 400 ────────────────────────
    def test_invalid_rating_returns_400(self):
        url = reverse('product-list', kwargs={'version': 'v1'})
        bad_payload = {**self.valid_payload, "rating": 9.9}
        response = self.client.post(url, bad_payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('rating', response.data)

    # ── Test 5: Delete product → 204 ──────────────────────────────────────────
    def test_delete_product_returns_204(self):
        product = Product.objects.create(
            name="Test Item", price=100, stock=10, rating=3.0, category="other"
        )
        url = reverse('product-detail', kwargs={'version': 'v1', 'pk': product.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
