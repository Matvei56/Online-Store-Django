from django.shortcuts import render
from django.http import HttpResponse
from .models import Product, Category
# Create your views here.

def index(request):
    products = Product.objects.all()
    category = Category.objects.get(id=1)
    return render(request,"first_django_app/index.html", {'products': products})

def product(request, id, slug):
    product = Product.objects.get(id=id)
    return render(request, 'first_django_app/product.html', {'product': product})