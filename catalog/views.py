from django.shortcuts import render
from django.http import HttpResponse

from catalog.models import Product, Contact


def home(request):
    latest_products = Product.objects.order_by('-created_at')[:5]
    print('Последние 5 созданных продуктов:')
    for product in latest_products:
        print(f'- {product.name}')
    return render(request, 'catalog/home.html', {'products': latest_products})


def contacts(request):
    contact = Contact.objects.first()
    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        message = request.POST.get('message')
        print(f'Имя: {name}, Телефон: {phone}, Сообщение: {message}')
        return HttpResponse(f'Спасибо, {name}! Ваше сообщение получено.')
    return render(request, 'catalog/contacts.html', {'contact': contact})
