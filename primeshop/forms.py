from django import forms
from django.contrib.auth.models import User
from .models import Product


# SIGNUP FORM
class SignupForm(forms.ModelForm):

    password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                'placeholder': 'Enter Password',
                'class': 'form-control'
            }
        )
    )

    class Meta:

        model = User

        fields = ['username', 'email', 'password']

        widgets = {

            'username': forms.TextInput(
                attrs={
                    'placeholder': 'Enter Username',
                    'class': 'form-control'
                }
            ),

            'email': forms.EmailInput(
                attrs={
                    'placeholder': 'Enter Email',
                    'class': 'form-control'
                }
            ),

        }


# LOGIN FORM
class LoginForm(forms.Form):

    username = forms.CharField(
        widget=forms.TextInput(
            attrs={
                'placeholder': 'Enter Username',
                'class': 'form-control'
            }
        )
    )

    password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                'placeholder': 'Enter Password',
                'class': 'form-control'
            }
        )
    )


# PRODUCT FORM
class ProductForm(forms.ModelForm):

    class Meta:

        model = Product

        fields = [
            'name',
            'price',
            'offer_percentage',
            'category',
            'description',
            'image',
            'stock'
        ]

        widgets = {

            'name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Product Name'
                }
            ),

            'price': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Price'
                }
            ),

            'offer_percentage': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Offer %'
                }
            ),

            'category': forms.Select(
                attrs={
                    'class': 'form-control'
                }
            ),

            'description': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Description',
                    'rows': 4
                }
            ),

            'image': forms.FileInput(
                attrs={
                    'class': 'form-control'
                }
            ),

            'stock': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Stock'
                }
            ),

        }
class ProductForm(forms.ModelForm):

    class Meta:
        model = Product
        fields = [
            'name',
            'price',
            'offer_percentage',
            'category',
            'description',
            'image',
            'stock'
        ]