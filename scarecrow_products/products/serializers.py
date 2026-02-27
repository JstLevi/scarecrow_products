from rest_framework import serializers
from .models import Product


class ProductSerializer(serializers.ModelSerializer):

    class Meta:
        model = Product
        fields = '__all__'

    # ── Validation Rule 1: Price must not be negative ──────────────────────────
    def validate_price(self, value):
        if value < 0:
            raise serializers.ValidationError("Price must not be negative.")
        return value

    # ── Validation Rule 2: Rating must be between 1 and 5 ─────────────────────
    def validate_rating(self, value):
        if not (1.0 <= value <= 5.0):
            raise serializers.ValidationError("Rating must be between 1 and 5.")
        return value

    # ── Validation Rule 3: Stock must not be negative ─────────────────────────
    def validate_stock(self, value):
        if value < 0:
            raise serializers.ValidationError("Stock must not be below 0.")
        return value

        # oo sakto na serializers
