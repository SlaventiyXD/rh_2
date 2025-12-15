from re import search
from unicodedata import category

from django.shortcuts import render, redirect, get_object_or_404
from .models import *
# Create your views here.

def list_products(request):
    products = Products.objects.all()

    filter_products = request.GET.get('filter_products', '')
    if filter_products:
        products = products.filter(category__name__icontains=filter_products)

    return render(request, 'list_products.html', {
        'products': products,
        'filter_products': filter_products
    })

def add_products(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        price = request.POST.get('price')
        category_id = request.POST.get('category_id')

        category = Category.objects.get(id = category_id)

        product = Products.objects.create(
            name = name,
            price = price,
            category = category,
        )
        return redirect('list_products')

    categories = Category.objects.all()
    return render(request, 'add_products.html', {'categories': categories})

def delete_products(request, product_id):
    if request.method == 'POST':
        product = get_object_or_404(Products, id = product_id)
        product.delete()

        return redirect('list_products')
    return render(request, 'list_products.html')

