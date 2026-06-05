from django.db import models
from django.contrib.auth.models import User


# CATEGORY MODEL
class Category(models.Model):

    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


# PRODUCT MODEL
class Product(models.Model):

    name = models.CharField(max_length=200)

    price = models.FloatField()

    offer_percentage = models.IntegerField(default=0)

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE
    )

    description = models.TextField()

    image = models.ImageField(
        upload_to='products/'
    )

    stock = models.IntegerField(default=0)

    def __str__(self):
        return self.name

    @property
    def offer_price(self):

        return int(
            self.price - (
                self.price *
                self.offer_percentage / 100
            )
        )


# CART MODEL
class Cart(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE
    )

    quantity = models.IntegerField(default=1)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):

        return f"{self.user.username} - {self.product.name}"

    def total_price(self):

        return self.quantity * self.product.offer_price


# ORDER MODEL
class Order(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    name = models.CharField(max_length=200)

    phone = models.CharField(max_length=20)

    email = models.EmailField()

    city = models.CharField(max_length=100)

    pincode = models.CharField(max_length=20)

    address = models.TextField()

    payment_method = models.CharField(max_length=100)

    notes = models.TextField(
        blank=True,
        null=True
    )

    total_price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return self.name


# ORDER ITEM MODEL
class OrderItem(models.Model):

    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE
    )

    quantity = models.PositiveIntegerField(default=1)

    def total_price(self):

        return self.quantity * self.product.offer_price