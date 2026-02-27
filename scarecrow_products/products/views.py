from rest_framework.viewsets import ModelViewSet
from .models import Product
from .serializers import ProductSerializer


class ProductViewSet(ModelViewSet):
    """
    Full CRUD ViewSet for Product.

    Supports:
      GET    /api/v1/products/         — list all products
      POST   /api/v1/products/         — create a product
      GET    /api/v1/products/{id}/    — retrieve a product
      PUT    /api/v1/products/{id}/    — update a product
      PATCH  /api/v1/products/{id}/    — partial update
      DELETE /api/v1/products/{id}/    — delete a product
    """
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
