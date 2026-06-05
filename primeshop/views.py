from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Cart, CartItem
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from .models import CartItem
from django.contrib import messages
from django.contrib.auth.decorators import login_required

def home(request):
    products = Product.objects.all()
    return render(request, 'home.html', {'products': products})
@login_required(login_url='login')
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart,created = Cart.objects.get_or_create(user=request.user)

    item,created = CartItem.objects.get_or_create(cart=cart, product=product)
    item.quantity += 1
    item.save()
    messages.success(request, "✅ Item added to cart!")
    return redirect('home')


def add_item(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart, created = Cart.objects.get_or_create(user=request.user)

    item, created = CartItem.objects.get_or_create(cart=cart, product=product)

    if not created:
        item.quantity += 1
    item.save()

    return redirect('cart')


def cart_page(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    items = CartItem.objects.filter(cart=cart)

    total = sum(item.total_price for item in items)

    return render(request, 'cart.html', {
        'items': items,
        'total': total
    })


def remove_item(request, item_id):
    item = get_object_or_404(CartItem, id=item_id)
    item.delete()
    return redirect('cart')



def login_page(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})

    return render(request, 'login.html')


def logout_user(request):
    logout(request)
    return redirect('login')


def signup_page(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm = request.POST.get('confirm_password')

        if password != confirm:
            return render(request, 'signup.html', {'error': 'Passwords do not match'})

        if User.objects.filter(username=username).exists():
            return render(request, 'signup.html', {'error': 'Username already exists'})

        User.objects.create_user(username=username, email=email, password=password)
        return redirect('login')

    return render(request, 'signup.html')
def increase_qty(request, item_id):
    item = CartItem.objects.get(id=item_id)
    item.quantity += 1
    item.save()
    return redirect('cart')


def decrease_qty(request, item_id):
    item = CartItem.objects.get(id=item_id)

    if item.quantity > 1:
        item.quantity -= 1
        item.save()
    else:
        item.delete()

    return redirect('cart')


@login_required(login_url='login')
def checkout(request):
    items = CartItem.objects.all()
    total = sum(item.total_price for item in items)

    if request.method == "POST":
        # You can save order here later
        items.delete()  # clear cart after order
        return redirect('home')

    return render(request, 'checkout.html', {
        'items': items,
        'total': total
    })
def buy_now(request):
    if not request.user.is_authenticated:
        messages.warning(request, "⚠️ Please login first to buy products!")
        return redirect('login')

    messages.success(request, "✅ Order placed successfully!")
    return redirect('home')  # or checkout page
