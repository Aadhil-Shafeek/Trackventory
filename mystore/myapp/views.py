from django.shortcuts import render
from .models import Product
from .models import Sale

# Create your views here.

def add_product(request):
    if request.method == "POST":
        user_obj = Product()
        user_obj.name = request.POST.get('name')
        user_obj.price = request.POST.get('price')
        user_obj.stock = request.POST.get('stock')
        user_obj.save()

        return render(request, 'add_product.html', {'message': 'Product added successfully!'})

    return render(request, 'add_product.html')

def record_sale(request):
    if request.method == "POST":
        product_id = request.POST.get('product_id')
        quantity = int(request.POST.get('quantity'))

        try:
            product = Product.objects.get(id=product_id)
            if product.stock >= quantity:
                product.stock -= quantity
                product.save()

                Sale.objects.create(product=product, quantity=quantity)

                return render(request, 'record_sale.html', {'message': 'Sale recorded successfully!'})
            else:
                return render(request, 'record_sale.html', {'error': 'Insufficient stock!'})
        except Product.DoesNotExist:
            return render(request, 'record_sale.html', {'error': 'Product not found!'})

    products = Product.objects.all()
    return render(request, 'record_sale.html', {'products': products})

def sale_report(request):
    sales = Sale.objects.select_related('product').all()
    return render(request, 'sale_report.html', {'sales': sales})

def update_stock(request):
    if request.method == "POST":
        product_id = request.POST.get('product_id')
        quaqntity = int(request.POST.get('quantity'))
        try:
            product = Product.objects.get(id=product_id)
            product.stock += quaqntity
            product.save()
            return render(request, 'update_stock.html', {'message': 'Stock updated successfully!'})
        except Product.DoesNotExist:
            return render(request, 'update_stock.html', {'error': 'Product not found!'})
    products = Product.objects.all()
    return render(request, 'update_stock.html', {'products': products})