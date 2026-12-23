# from django.shortcuts import render
from .serializer import ProductSerializer
from .models import Product
from rest_framework import viewsets

# Create your views here.
class ProductsView(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


