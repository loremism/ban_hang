from django.shortcuts import render, get_object_or_404
from rau_cu_app.models import Blog, Sell, About


# Create your views here.
def index(request):
    return render(request, "index.html")
def shopping_cart(request):
    return render(request, "shopping_cart.html")
def category(request):
    return render(request, "category.html")
def sell(request):
    accSell = Sell.objects.all()
    dict = {
        'title': "Sell",
        'accSell': accSell
    }
    return render(request, "sell.html", dict)
def sell_detail(request, pk ):
    sells = Sell.objects.all
    #accService = Service.objects.get(pk=pk) # cach 1
    sell = get_object_or_404(Sell, pk=pk) # cach 2
    dic = {
        'title': "Blog Detail",
        'sell': sell,
        'sells': sells,
    }
    return render(request, "sell_detail.html", context=dic)
def login(request):
    return render(request, "login.html")
def blog(request):
    accBlog = Blog.objects.all()
    dict = {
        'title': "Blog",
        'accBlog': accBlog,
    }
    return render(request, "blog.html", context=dict)
def blog_detail(request, pk ):
    blogs = Blog.objects.all
    #accService = Service.objects.get(pk=pk) # cach 1
    blog = get_object_or_404(Blog, pk=pk) # cach 2
    dic = {
        'title': "Blog Detail",
        'blog': blog,
        'blogs': blogs,
    }
    return render(request, "blog_detail.html", context=dic)
def about(request):
    accAbout = About.objects.all()
    dict = {
        'title': "About",
        'accAbout': accAbout,
    }
    return render(request, "about.html", context=dict)

from django.shortcuts import render

def checkout(request):
    # Giả lập dữ liệu cart
    cart_items = [
        {"name": "Growers cider", "desc": "Brief description", "price": 12, "qty": 1},
        {"name": "Fresh grapes", "desc": "Brief description", "price": 8, "qty": 1},
        {"name": "Heinz tomato ketchup", "desc": "Brief description", "price": 5, "qty": 1},
    ]
    total = sum(item['price'] * item['qty'] for item in cart_items)

    context = {
        "cart_items": cart_items,
        "total": total,
    }
    return render(request, "checkout.html", context)

def wishlist(request):
    # Giả lập dữ liệu wishlist
    wishlist_items = [
        {"name": "Growers cider", "price": 12},
        {"name": "Fresh grapes", "price": 8},
        {"name": "Heinz tomato ketchup", "price": 5},
    ]
    context = {
        "wishlist_items": wishlist_items
    }
    return render(request, "wishlist.html", context)


def cart(request):
    items = [
        {'name': 'Rau muống', 'price': 10, 'quantity': 2},
        {'name': 'Cà rốt', 'price': 15, 'quantity': 1},
        {'name': 'Cải thìa', 'price': 12, 'quantity': 3},
    ]
    total = sum([item['price'] * item['quantity'] for item in items])

    return render(request, 'cart.html', {'items': items, 'total': total})
