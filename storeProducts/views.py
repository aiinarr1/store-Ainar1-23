from django.shortcuts import render, HttpResponseRedirect, get_object_or_404
from .models import Product, ProductCategory, Basket
from users_app.models import User
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required

def index(request):
    context = {
        'title': 'Store',
        'welcome_message': 'Welcome to Store!',
        'categories': ProductCategory.objects.all(),  
    }
    return render(request, 'storeProducts/index.html', context)


def products(request, category_id=None, page_number=1):
    products =  Product.objects.filter(category_id=category_id) if category_id else Product.objects.all()
    per_page = 3
    paginator = Paginator(products, per_page)
    products_paginator = paginator.page(page_number)
    context = {
        'title': 'Store',
        'categories': ProductCategory.objects.all(),  
        'products': products_paginator,
        'page_obj': products_paginator,
    }
    return render(request, 'storeProducts/products.html', context)



def profile(request):
    context = {
        'title': 'Profile'
    }
    return render(request, 'storeProducts/profile.html', context)



@login_required
def basket_add(request, product_id):
    product = Product.objects.get(id=product_id)
    baskets = Basket.objects.filter(user=request.user, product=product) 
    
    if not baskets.exists():
        Basket.objects.create(user=request.user, product=product, quantity=1)
    else:
        basket = baskets.first()
        basket.quantity += 1
        basket.save()

    return HttpResponseRedirect(request.META.get('HTTP_REFERER'))


def basket_remove(request, basket_id):
    basket = Basket.objects.get(id=basket_id)
    basket.delete()
    return HttpResponseRedirect(request.META.get('HTTP_REFERER'))
