"""
URL configuration for ban_rau_cu project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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

from django.contrib import admin
from django.urls import path
from rau_cu_app import views
urlpatterns = [
    path("admin/", admin.site.urls),
    path('', views.index, name='index'),
    path('index/', views.index, name='index'),
    path('shopping_cart/',views.shopping_cart, name='shopping_cart'),
    path('category/', views.category, name='category'),
    path ('sell/', views.sell, name='sell'),
    path("sell_detail/<int:pk>", views.sell_detail, name="sell_detail"),
    path('login/', views.login, name='login'),
    path('blog/', views.blog, name='blog'),
    path("blog_detail/<int:pk>", views.blog_detail, name="blog_detail"),
    path('about/', views.about, name='about'),
    path('checkout/', views.checkout, name='checkout'),
    path('wishlist/', views.wishlist, name='wishlist'),
    path('cart/', views.cart, name='cart'),
]
