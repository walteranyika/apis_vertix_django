from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from app.models import Product
from app.serializers import ProductSerializer

# GET /api/v1/products
# GET /api/v1/products/89
# POST /api/v1/products
# DELETE /api/v1/products/65

# PUT /api/v1/products/65
# PATCH /api/v1/products/65

# Create your views here.
# postman
class ProductListAPIView(APIView):
    def get(self, request):
        products = Product.objects.all()  ## select * from products
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# localhost:8000/api/products/7
# 200, 201, 400, 401, 403, 404, 500
class ProductDetailAPIView(APIView):
    def get(self, request, pk):
        product = Product.objects.get(id=pk)  # select * from products where id=7
        serializer = ProductSerializer(product)
        return Response(serializer.data)

    def put(self, request, pk):
        product = Product.objects.get(id=pk)
        serializer = ProductSerializer(instance=product, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        product = Product.objects.get(id=pk)
        product.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# delete many product [1, 6, 8]
# fetch by category

# CORS
# pip install django-cors-headers
# pip freeze > requirements.txt