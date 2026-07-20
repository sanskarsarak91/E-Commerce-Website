from django.shortcuts import render
from django.http import HttpResponse

from .models.product import product
from .models.category import Category


def home(request):
    products = product.get_all_product();
    category = Category.get_all_categories()
    #print(products) 
    data = {}
    data['product'] = products 
    data['category'] = category   
    return render(request,'home.html', data)