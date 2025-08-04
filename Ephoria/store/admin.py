from django.contrib import admin
from store.models import Product,Category,Spotlight

# Register your models here.
admin.site.register(Spotlight)
admin.site.register(Category)
admin.site.register(Product)

