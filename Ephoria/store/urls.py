from django.urls import path
from .views import homepage,category,product,search

urlpatterns = [
    path('',homepage,name='homepage' ),
    path('category/<str:foo>',category, name='category'),
    path('product/<int:pk>',product, name='product'),
    path('search/',search, name='search'),
    path('search/',search, name='search'),
] 
