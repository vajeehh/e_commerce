from django.contrib import admin
from .models import Category, Product, Cart, OrderItem,Order
admin.site.register(Order)
admin.site.register(OrderItem)
# CATEGORY ADMIN
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):

    list_display = ['id', 'name']

    search_fields = ['name']


# PRODUCT ADMIN
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):

    list_display = [
        'id',
        'name',
        'category',
        'price',
        'offer_percentage',
        'offer_price_display',
        'stock'
    ]

    list_filter = [
        'category'
    ]

    search_fields = [
        'name'
    ]

    list_editable = [
        'price',
        'offer_percentage',
        'stock'
    ]

    def offer_price_display(self, obj):

        return obj.offer_price

    offer_price_display.short_description = "Offer Price"


# CART ADMIN
@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):

    list_display = [
        'id',
        'user',
        'product',
        'quantity',
        'created_at'
    ]

    list_filter = [
        'created_at'
    ]

    search_fields = [
        'user__username',
        'product__name'
    ]
