"""
URL configuration for e_commerce project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
urlpatterns = [

    path('', views.home, name='home'),
    path('cart/', views.cart, name='cart'),
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('checkout/', views.checkout, name='checkout'),
    path('add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('remove/<int:item_id>/', views.remove_item, name='remove_item'),
    path('increase/<int:item_id>/', views.increase_quantity, name='increase_quantity'),
    path('decrease/<int:item_id>/', views.decrease_quantity, name='decrease_quantity'),
    path('checkout/', views.checkout, name='checkout'),
    path('logout/', views.logout_view, name='logout'),
    path('category/<str:name>/',views.category_products,name='category_products'),
    path('product/<int:id>/',views.product_detail,name='product_detail'),
    path('password-reset/',auth_views.PasswordResetView.as_view(template_name='forgot_password.html'),name='password_reset'),
    path('password-reset/done/',auth_views.PasswordResetDoneView.as_view(template_name='password_reset_done.html'),name='password_reset_done'),
    path('reset/<uidb64>/<token>/',auth_views.PasswordResetConfirmView.as_view(template_name='password_reset_confirm.html'),name='password_reset_confirm'),
    path('reset/done/',auth_views.PasswordResetCompleteView.as_view(template_name='password_reset_complete.html'),name='password_reset_complete'),
    path('contact/', views.contact, name='contact'),
    path('new-arrivals/', views.new_arrivals, name='new_arrivals'),
    path('invoice/<int:order_id>/',views.invoice,name='invoice'),
    path('search/',views.search_products,name='search_products'),
    path('add-product/',views.add_product,name='add_product'),
    path('profile/',views.profile,name='profile'),
    path('admin-dashboard/',views.admin_dashboard,name='admin_dashboard'),
    path('products/',views.product_list,name='product_list'),
    path('orders/',views.orders_list,name='orders_list'),
    path('users/',views.users_list,name='users_list'),
    path('payments/',views.payment_list,name='payment_list'),
    path('settings/',views.settings_page,name='settings_page'),
    path('edit-product/<int:id>/',views.edit_product,name='edit_product'),
    path('delete-product/<int:id>/',views.delete_product,name='delete_product'),


 
]