from django.db import models

# Create your models here.
class Category(models.Model):
	name = models.CharField(max_length=50)

	def __str__(self):
		return self.name
	

class Product(models.Model):
	name = models.CharField(max_length=100)
	price = models.DecimalField(default=0, decimal_places=2, max_digits=6)
	category = models.ForeignKey(Category, on_delete=models.CASCADE, default=1)
	description = models.CharField(max_length=250, default='', blank=True, null=True)
	image = models.ImageField(upload_to='uploads/product/')

	def __str__(self):
		return self.name


class Spotlight(models.Model):
	name=models.CharField(max_length=220, default="Untitled Spotlight")
	image = models.ImageField(upload_to='uploads/spotlight/')
	
	def __str__(self):
		return self.name




	