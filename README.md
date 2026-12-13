# Ex02 Django ORM Web Application
## Date: 
1-12-2026
## AIM
To develop a Django application to manage an online food delivery platform like Zomato/Swiggy using Object Relational Mapping (ORM).



## ENTITY RELATIONSHIP DIAGRAM



## DESIGN STEPS

### STEP 1:
Clone the problem from GitHub

### STEP 2:
Create a new app in Django project

### STEP 3:
Enter the code for admin.py and models.py

### STEP 4:
Execute Django admin and create details for 10 books

## PROGRAM
```
admin.py
from django.contrib import admin
from .models import Restaurant, FoodItem, Customer, Order

admin.site.register(Restaurant)
admin.site.register(FoodItem)
admin.site.register(Customer)
admin.site.register(Order)

models.py
from django.db import models


class Restaurant(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    rating = models.FloatField(default=0)

    def __str__(self):
        return self.name

class FoodItem(models.Model):
    restaurant = models.ForeignKey(
        Restaurant,
        on_delete=models.CASCADE
    )

    name = models.CharField(max_length=100)
    price = models.FloatField()
    description = models.TextField()

    def __str__(self):
        return self.name

class Customer(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    address = models.TextField()

    def __str__(self):
        return self.name

class Order(models.Model):
    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE
    )

    food_items = models.ManyToManyField(FoodItem)

    order_date = models.DateTimeField(auto_now_add=True)

    status = models.CharField(
        max_length=30,
        default="Pending"
    )

    def __str__(self):
        return f"Order {self.id} - {self.customer.name}"

home.html

```html
<!DOCTYPE html>
<html>
<head>
    <title>Foodie - Food Delivery</title>
    {% load static %}
    <link rel="stylesheet" href="{% static 'orders/style.css' %}">
</head>

<body>

<header>
    <h1>🍔 Foodie</h1>
    <nav>
        <a href="/">Home</a>
        <a href="#restaurants">Restaurants</a>
        <a href="#about">About</a>
    </nav>
</header>

<section class="hero">
    <h2>Delicious Food Delivered To Your Door</h2>
    <p>Discover the best restaurants around you.</p>
    <a href="#restaurants" class="btn">Explore Food</a>
</section>

<section id="restaurants">
    <h2>Popular Restaurants</h2>

    <div class="container">

        <div class="card">
            <img src="https://images.unsplash.com/photo-1513104890138-7c749659a591?w=500">
            <h3>Pizza Palace</h3>
            <p>Delicious Italian Pizza</p>
            <button>View Menu</button>
        </div>

        <div class="card">
            <img src="https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=500">
            <h3>Burger House</h3>
            <p>Fresh and tasty burgers</p>
            <button>View Menu</button>
        </div>

        <div class="card">
            <img src="https://images.unsplash.com/photo-1589302168068-964664d93dc0?w=500">
            <h3>Indian Kitchen</h3>
            <p>Authentic Indian food</p>
            <button>View Menu</button>
        </div>

    </div>
</section>

<footer id="about">
    <p>© 2026 Foodie | Online Food Delivery System</p>
</footer>

</body>
</html>
```
```



## OUTPUT

![alt text](3a8ccc26-fd01-455b-b322-8f6bbda418ee.png)
![alt text](<Screenshot 2026-12-13 101214.png>)
![alt text](<Screenshot 2026-12-13 102746.png>)

## RESULT
Thus the program for creating E-commerce website database using ORM hass been executed successfully
