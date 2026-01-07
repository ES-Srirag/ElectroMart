from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from Emapp.models import Category, Product
from django.core.files.storage import FileSystemStorage
from django.utils.datastructures import MultiValueDictKeyError
import datetime
from webapp.models import *
import webapp.views
from django.contrib import messages


def index_page(request):
    product_count = Product.objects.count()
    category_count = Category.objects.count()
    messages_count = ContactDb.objects.count()
    user_count = RegistrationDb.objects.all()
    date =datetime.datetime.now()
    return render(request, 'index.html', {'product_count': product_count, 'category_count': category_count, 'date': date,'messages_count': messages_count,'user_count': user_count})


def login_page(request):
    return render(request, 'Admin_login.html')

def admin_login(request):
    if request.method == "POST":
        un = request.POST.get('username')
        pswd = request.POST.get('password')

        if User.objects.filter(username=un).exists():
            user = authenticate(username=un, password=pswd)
            if user is not None:
                login(request, user)
                request.session['username'] = un
                messages.success(request, "Login successful!")
                return redirect(index_page)
            else:
                messages.error(request, "Invalid password!")
                return redirect(login_page)
        else:
            messages.error(request, "Username does not exist!")
            return redirect(login_page)

    return render(request, 'Admin_login.html')

def admin_logout(request):
    del request.session['username']
    del request.session['password']
    messages.success(request, "You have successfully logged out.")
    return redirect(login_page)




def add_category(request):
    return render(request, 'Add_Category.html')

def save_category(request):
    if request.method == "POST":
        category_name = request.POST.get('category_name')
        description = request.POST.get('description')
        cover_image = request.FILES.get('cover_image')

        if cover_image:
            fs = FileSystemStorage()
            file = fs.save(cover_image.name, cover_image)
        else:
            file = None

        Category.objects.create(category_name=category_name, description=description, cover_image=file)
        messages.success(request, "Category added successfully..!")
    return redirect('view_category')

def view_category(request):
    c = Category.objects.all()
    data = Category.objects.all()
    return render(request, "View_Category.html", {'data': data,'c': c})

def edit_category(request, category_id):
    category = Category.objects.get(id=category_id)
    return render(request, "Edit_Category.html", {'category': category})

def update_category(request, category_id):
    if request.method == "POST":
        category_name = request.POST.get('category_name')
        description = request.POST.get('description')

        try:
            img = request.FILES['cover_image']
            fs = FileSystemStorage()
            file = fs.save(img.name, img)
        except MultiValueDictKeyError:
            file = Category.objects.get(id=category_id).cover_image

        Category.objects.filter(id=category_id).update(
            category_name=category_name,
            description=description,
            cover_image=file
        )
        messages.success(request, "Category updated successfully!")
    return redirect('view_category')

def delete_category(request, category_id):
    Category.objects.filter(id=category_id).delete()
    messages.success(request, "Category deleted successfully!")
    return redirect('view_category')


def add_product(request):
    categories = Category.objects.all()
    return render(request, 'Add_Product.html', {'categories': categories})

def save_product(request):
    if request.method == "POST":
        name = request.POST.get('name')
        brand = request.POST.get('brand')
        category = request.POST.get('category')
        price = request.POST.get('price')
        description = request.POST.get('description')

        product_image = request.FILES.get('product_image')
        if product_image:
            fs = FileSystemStorage()
            file = fs.save(product_image.name, product_image)
        else:
            file = None

        Product.objects.create(
            name=name,
            brand=brand,
            category=category,
            price=price,
            description=description,
            product_image=file
        )
        messages.success(request, "Product added successfully!")
    return redirect('view_products')

def view_products(request):
    product = Product.objects.all()
    data = Product.objects.all()
    return render(request, "View_Products.html", {'data': data,'product': product})

def edit_product(request, product_id):
    product = Product.objects.get(id=product_id)
    categories = Category.objects.all()
    return render(request, "Edit_Product.html", {'product': product, 'categories': categories})

def update_product(request, product_id):
    if request.method == "POST":
        name = request.POST.get('name')
        brand = request.POST.get('brand')
        category = request.POST.get('category')
        price = request.POST.get('price')
        description = request.POST.get('description')

        try:
            img = request.FILES['product_image']
            fs = FileSystemStorage()
            filename = fs.save(f'product_images/{img.name}', img)
            file = filename
        except MultiValueDictKeyError:
            file = Product.objects.get(id=product_id).product_image

        Product.objects.filter(id=product_id).update(
            name=name,
            brand=brand,
            category=category,
            price=price,
            description=description,
            product_image=file
        )
        messages.success(request, "Product updated successfully!")

    return redirect('view_products')

def delete_product(request, product_id):
    Product.objects.filter(id=product_id).delete()
    messages.success(request, "Product deleted successfully!")
    return redirect('view_products')

def view_messages(request):
    data = ContactDb.objects.all()
    return render(request, "View_Messages.html",{'data' : data})

def view_users(request):
    data = RegistrationDb.objects.all()
    return render(request, "View_Users.html", {'data': data})

def delete_user(request, user_id):
    user = RegistrationDb.objects.get(id=user_id)
    user.delete()
    messages.success(request, "User deleted successfully!")
    return redirect('view_users')

def go_to_customer_home(request):
    return redirect('user_signin')