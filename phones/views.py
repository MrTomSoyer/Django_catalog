from django.shortcuts import render, redirect, get_object_or_404
from .models import Phone


def index(request):
    return redirect('catalog')


def show_catalog(request):
    sort_method = request.GET.get('sort', 'name')
    print(sort_method)
    phones = Phone.objects.all()
    if sort_method == 'name':
        phones = sorted(Phone.objects.all(), key=lambda phone: phone.name)
    elif sort_method == 'min_price':
        phones = sorted(Phone.objects.all(), key=lambda phone: phone.price)
    elif sort_method == 'max_price':
        phones = sorted(Phone.objects.all(), key=lambda phone: phone.price, reverse=True)

    template = 'catalog.html'
    context = {
        'phones': phones,
    }
    return render(request, template, context)


def show_product(request, slug):
    template = 'product.html'
    context = {
        'phone': get_object_or_404(Phone, slug=slug),
    }
    return render(request, template, context)
