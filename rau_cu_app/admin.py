from django.contrib import admin


from rau_cu_app.models import Category, Blog , Sell,About

# Register your models here.
admin.site.register(Category)
admin.site.register(Blog)
admin.site.register(Sell)
admin.site.register(About)