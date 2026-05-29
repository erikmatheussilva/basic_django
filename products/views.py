from django.shortcuts import redirect, render
from django.http import HttpResponse
from django.contrib import messages

from .models import Product

def view_products(request):
    products = Product.objects.all()

    for product in products:
        print(f"Product={product.name} Price={product.price}")
    
    return render(request, 'view_products.html', { 'products': products })

def view_form(request):
    
    return render(request, 'add_product.html')

def view_edit_form(request, id):
    
    # Fetch product and log price for debugging when editing
    product = Product.objects.get(id=id)
    try:
        print(f"Editing product id={id} price={product.price}")
    except Exception:
        print(f"Editing product id={id} (price unavailable)")
    return render(request, 'view_edit_form.html', { 'product': product })

def success_view(request):
    return render(request, 'success.html')

def add_product(request):
    if request.method == 'POST':
        name = request.POST.get('name').strip()
        quantity = request.POST.get('quantity')
        price = request.POST.get('price')
        perishable = request.POST.get('perishable') == 'true'

        if price:
            price = price.replace(',', '.')


        if not name:
            messages.error(request, 'Name is required')
            return redirect('../view_form/')
        
        # Save to database
        try:
            record = Product.objects.create(
                name=name,
                quantity=quantity,
                price=price,
                perishable=perishable
            )
            
            # Debug output
            print(f"Saved - Name: {name}, Quantity: {quantity}, Price: {price}, Perishable: {perishable}")
            
            messages.success(request, 'Data saved successfully!')
            return redirect('../success/')
            
        except Exception as e:
            messages.error(request, f'Error: {str(e)}')
            return redirect('../view_form/')
    
    return redirect('../view_products')

def delete_product(request, id):
    try:
        product = Product.objects.get(id=id)
        product.delete()
        messages.success(request, 'Product deleted successfully')
    except Product.DoesNotExist:
        messages.error(request, 'Product does not exist')
    except Exception as e:
        messages.error(request, f'Error: {str(e)}')
    return redirect('../view_products/')


def edit_product(request,id):
    if request.method == 'POST':
        name = request.POST.get('name').strip()
        quantity = request.POST.get('quantity')
        price = request.POST.get('price')
        perishable = request.POST.get('perishable') == 'true'

        if price:
            price = price.replace(',', '.')

        if not name:
            messages.error(request, 'Name is required')
            return redirect('../view_form/')
        
        # Save to database
        try:
            record = Product.objects.filter(id=id).update(
                name=name,
                quantity=quantity,
                price=price,
                perishable=perishable
            )
            
            # Debug output
            print(f"Updated - Name: {name}, Quantity: {quantity}, Price: {price}, Perishable: {perishable}")
            
            messages.success(request, 'Data saved successfully!')
            return redirect('../success/')
            
        except Exception as e:
            messages.error(request, f'Error: {str(e)}')
            return redirect('../view_form/')
    
    return redirect('../view_products')