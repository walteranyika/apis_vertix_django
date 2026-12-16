# serializers == translater
from rest_framework import serializers

from app.models import Product


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__' # ['id', 'title','created_at']

# create / fetch list / fetch one / delete / update