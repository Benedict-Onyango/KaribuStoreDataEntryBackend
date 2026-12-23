from django.db import models

# Create your models here.
class Product(models.Model):
    barcode=models.CharField(max_length=30, unique=True, null=False,blank=False)
    name=models.CharField(max_length=200)
    cost_price = models.DecimalField(max_digits=10, decimal_places=2, db_default=0.00)
    price = models.DecimalField(max_digits=10, decimal_places=2, db_default=0.00)
    discount = models.DecimalField(max_digits=10, decimal_places=2, db_default=0.00)
    category=models.CharField(max_length=50)
    quantity_left = models.IntegerField(db_default=0)
    reorder_level= models.IntegerField(db_default=0)
    product_description = models.CharField(max_length=250,db_default="",null=True)
    units_per_package= models.IntegerField(db_default=0)


