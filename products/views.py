from django.shortcuts import render, redirect
from django.http import HttpResponse
products = [
       {'id': 1, 'name': 'Laptop', 'price': 1200, 'description': 'High-performance laptop for professionals'},
       {'id': 2, 'name': 'Mouse', 'price': 25, 'description': 'Ergonomic wireless mouse'},
       {'id': 3, 'name': 'Keyboard', 'price': 75, 'description': 'Mechanical gaming keyboard'},
   ]

   # This will simulate a small database ID counter
next_id = 4

def index(request):
   return render(request, 'products.html', {'products': products})

def add_product(request):
    global next_id
    if request.method == 'POST':
           name = request.POST['name']
           price = request.POST['price']
           description = request.POST['description']
           products.append({'id': next_id, 'name': name, 'price': float(price), 'description': description})
           next_id += 1
    return redirect('index')
    return HttpResponse('Add product page')  # Should come with form

def edit_product(request, product_id):
    if request.method == 'POST':
        for product in products:
            if product['id'] == product_id:
                product['name'] = request.POST['name']
                product['price'] = float(request.POST['price'])
                product['description'] = request.POST['description']
                break
    return redirect('index')
    return HttpResponse('Edit product page')  # Should come with form

def delete_product(request, product_id):
    global products
    products = [product for product in products if product['id'] != product_id]
    return redirect('index')