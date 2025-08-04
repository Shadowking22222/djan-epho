from django.shortcuts import render,redirect
from django.shortcuts import get_object_or_404
# from django.contrib.auth import authenticate, login, logout
# from .forms import SignUpForm
# from django.contrib import messages
# from django.contrib.auth.models import User
from store.models import Spotlight,Category,Product

# Create your views here.

from django.shortcuts import render
from .models import Product
from django.db.models import Q

def search(request):
    query = request.GET.get('q')
    results = []

    if query:
        results = Product.objects.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query) |
            Q(category__name__icontains=query)
        )

    return render(request, 'search_results.html', {
        'results': results,
        'query': query,
    })


# home page view
def homepage(request):
    spotlight=Spotlight.objects.all()
    return render(request,'index.html',{"spotlight":spotlight})

# Product detailes

def product(request, pk):
    product = get_object_or_404(Product, id=pk)
    category = product.category
    related_products = Product.objects.filter(category=category).exclude(id=pk)
    return render(request, "product.html", {'products': product, 'prod': related_products})

# category page view
def category(request, foo):
    category = get_object_or_404(Category, name=foo)
    products = Product.objects.filter(category=category)
    return render(request, 'category.html', {'products': products, 'category': category})

