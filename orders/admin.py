from django.contrib import admin
from .models import Restaurant, FoodItem, Customer, Order

admin.site.register(Restaurant)
admin.site.register(FoodItem)
admin.site.register(Customer)
admin.site.register(Order)