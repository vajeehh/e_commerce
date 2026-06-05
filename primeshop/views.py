from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Product, Cart, Order, OrderItem
from django.db.models import Q
from django.contrib.admin.views.decorators import staff_member_required
from .models import Product, Category
from django.db.models import Sum
from .models import Product, Order
from datetime import date
from .models import Product
from .forms import ProductForm
# HOME PAGE
def home(request):

    products = Product.objects.all()

    cart_count = 0

    if request.user.is_authenticated:
        cart_count = Cart.objects.filter(user=request.user).count()

    context = {
        'products': products,
        'cart_count': cart_count,
    }

    return render(request, 'home.html', context)


# SIGNUP
def signup_view(request):

    if request.method == "POST":

        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():

            messages.error(request, "Username already exists")

            return redirect('signup')

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(request, "Account created successfully")

        return redirect('login')

    return render(request, 'signup.html')


# LOGIN
def login_view(request):

    if request.method == "POST":

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            messages.success(request, "Login successful")

            return redirect('home')

        else:

            messages.error(request, "Invalid username or password")

    return render(request, 'login.html')


# LOGOUT
def logout_view(request):

    logout(request)

    messages.success(
        request,
        "Logged out successfully"
    )

    return redirect('login')

# ADD TO CART
@login_required
def add_to_cart(request, product_id):

    product = Product.objects.get(id=product_id)

    cart_item, created = Cart.objects.get_or_create(
        user=request.user,
        product=product
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    # CLEAR OLD MESSAGES
    storage = messages.get_messages(request)

    for message in storage:
        pass

    # NEW MESSAGE
    messages.success(
        request,
        f"{product.name} added to cart successfully!"
    )

    return redirect('cart')

# CART PAGE
@login_required
def cart(request):

    cart_items = Cart.objects.filter(user=request.user)

    total = 0

    for item in cart_items:

        total += item.total_price()

    cart_count = cart_items.count()

    return render(
        request,
        'cart.html',
        {
            'cart_items': cart_items,
            'total': total,
            'cart_count': cart_count
        }
    )

# REMOVE ITEM
@login_required
def remove_item(request, item_id):

    item = get_object_or_404(
        Cart,
        id=item_id,
        user=request.user
    )

    item.delete()

    messages.success(request, "Item removed")

    return redirect('cart')


# INCREASE QUANTITY
@login_required
def increase_quantity(request, item_id):

    item = get_object_or_404(
        Cart,
        id=item_id,
        user=request.user
    )

    item.quantity += 1

    item.save()

    return redirect('cart')


# DECREASE QUANTITY
@login_required
def decrease_quantity(request, item_id):

    item = get_object_or_404(
        Cart,
        id=item_id,
        user=request.user
    )

    if item.quantity > 1:

        item.quantity -= 1

        item.save()

    else:
        item.delete()

    return redirect('cart')


@login_required
def checkout(request):

    items = Cart.objects.filter(user=request.user)

    total = sum(item.total_price() for item in items)

    if request.method == "POST":

        name = request.POST.get('name')
        phone = request.POST.get('phone')
        city = request.POST.get('city')
        pincode = request.POST.get('pincode')
        address = request.POST.get('address')
        email = request.POST.get('email')
        payment = request.POST.get('payment')
        notes = request.POST.get('notes')

        # CREATE ORDER
        order = Order.objects.create(

            user=request.user,
            name=name,
            phone=phone,
            city=city,
            pincode=pincode,
            address=address,
            email=email,
            payment_method=payment,
            notes=notes,
            total_price=total
        )

        # SAVE ORDER ITEMS
        for item in items:

            OrderItem.objects.create(

                order=order,
                product=item.product,
                quantity=item.quantity
            )

        # CLEAR CART
        items.delete()

        messages.success(
            request,
            "Order placed successfully!"
        )

        return redirect('invoice', order.id)

    return render(
        request,
        'checkout.html',
        {
            'items': items,
            'total': total
        }
    )
def category_products(request, name):

    products = Product.objects.filter(
        category__name=name
    )

    return render(
        request,
        'category_products.html',
        {
            'products': products,
            'category_name': name
        }
    )
def product_detail(request, id):

    product = Product.objects.get(id=id)

    return render(
        request,
        'product_detail.html',
        {
            'product': product
        }
    )
def contact(request):

    return render(request, 'contact.html')
def new_arrivals(request):

    products = Product.objects.order_by('-id')[:8]

    context = {
        'products': products
    }

    return render(request, 'new_arrivals.html', context)
@login_required
def invoice(request, order_id):

    order = get_object_or_404(
        Order,
        id=order_id,
        user=request.user
    )

    items = OrderItem.objects.filter(order=order)

    return render(
        request,
        'invoice.html',
        {
            'order': order,
            'items': items
        }
    )


def search_products(request):

    query = request.GET.get('q')

    products = Product.objects.filter(

        Q(name__icontains=query) |
        Q(category__name__icontains=query)

    )

    return render(

        request,
        'search.html',
        {
            'products': products,
            'query': query
        }
    )



@staff_member_required
def add_product(request):

    categories = Category.objects.all()

    if request.method == "POST":

        name = request.POST.get('name')
        price = request.POST.get('price')
        offer = request.POST.get('offer')
        category_id = request.POST.get('category')
        description = request.POST.get('description')
        stock = request.POST.get('stock')
        image = request.FILES.get('image')

        category = Category.objects.get(id=category_id)

        Product.objects.create(
            name=name,
            price=price,
            offer_percentage=offer,
            category=category,
            description=description,
            stock=stock,
            image=image
        )

        messages.success(request, "Product Added Successfully")

        return redirect('home')

    return render(
        request,
        'add_product.html',
        {
            'categories': categories
        }
    )
@login_required
def profile(request):

    return render(
        request,
        'profile.html'
    )




def admin_dashboard(request):

    total_products = Product.objects.count()

    total_orders = Order.objects.count()

    total_users = User.objects.count()

    total_revenue = Order.objects.aggregate(
        total=Sum('total_price')
    )['total'] or 0

    # TODAY SALES
    today_sales = Order.objects.filter(
        created_at=date.today()
    ).aggregate(
        Sum('total_price')
    )['total_price__sum'] or 0

    recent_orders = Order.objects.all().order_by('-id')[:6]

    context = {

        'total_products': total_products,

        'total_orders': total_orders,

        'total_users': total_users,

        'total_revenue': total_revenue,

        'today_sales': today_sales,

        'recent_orders': recent_orders,
    }

    return render(
        request,
        'admin_dashboard.html',
        context
    )

def product_list(request):

    products = Product.objects.all()

    context = {
        'products': products
    }

    return render(request,'products.html',context)


def orders_list(request):

    orders = Order.objects.all().order_by('-id')

    context = {
        'orders': orders
    }

    return render(request,'orders.html',context)


def users_list(request):
    return render(request,'users.html')


def payment_list(request):
    return render(request,'payments.html')


def settings_page(request):
    return render(request,'settings.html')
def edit_product(request, id):

    product = get_object_or_404(Product, id=id)

    form = ProductForm(
        request.POST or None,
        request.FILES or None,
        instance=product
    )

    if form.is_valid():

        form.save()

        return redirect('admin_dashboard')

    return render(
        request,
        'edit_product.html',
        {'form': form}
    )
def delete_product(request, id):

    product = get_object_or_404(Product, id=id)

    product.delete()

    return redirect('admin_dashboard')