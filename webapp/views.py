from django.shortcuts import render, redirect
from Emapp.models import Category, Product
from webapp.models import RegistrationDb,ContactDb,CartDb,CheckoutDb
from django.contrib import messages
import razorpay
import random
# Create your views here.
def home_page(request):
    cart_total = 0
    uname = request.session.get('Name')
    if uname:
        cart_total = CartDb.objects.filter(Username=uname).count()
    
    category = Category.objects.all()
    
    
    all_products = list(Product.objects.all())
    
    
    featured_products = random.sample(all_products, min(len(all_products), 8))
    
    return render(request, 'Home.html', {
        'category': category,
        'cart_total': cart_total,
        'featured_products': featured_products
    })

def about_page(request):
    cart_total = 0
    uname = request.session.get('Name')
    if uname:
        cart_total = CartDb.objects.filter(Username=uname).count()
    category = Category.objects.all()
    return render(request, 'About.html', {'category': category,'cart_total': cart_total})

def popular_products(request):
    cart_total = 0
    uname = request.session.get('Name')
    if uname:
        cart_total = CartDb.objects.filter(Username=uname).count()
    products = Product.objects.all()
    category = Category.objects.all()
    return render(request, 'Popular_Products.html', {'products': products,'category': category,'cart_total': cart_total})

def contact_us(request):
    cart_total = 0
    uname = request.session.get('Name')
    if uname:
        cart_total = CartDb.objects.filter(Username=uname).count()
    category = Category.objects.all()
    return render(request, 'Contact_us.html', {'category': category,'cart_total': cart_total})

def filtered_products(request, product_category):
    cart_total = 0
    uname = request.session.get('Name')
    if uname:
        cart_total = CartDb.objects.filter(Username=uname).count()
    products = Product.objects.filter(category=product_category)
    category_nav = Category.objects.all()
    category = Category.objects.filter(category_name=product_category)
    return render(request, 'Filtered_Products.html', {'products': products,'category': category,'category_nav': category_nav,'cart_total': cart_total})


def single_product(request, product_id):

    product = Product.objects.get(id=product_id)


    cart_total = 0
    uname = request.session.get('Name')
    if uname:
        cart_total = CartDb.objects.filter(Username=uname).count()


    category = Category.objects.all()

    return render(request, 'Single_Product.html', {
        'product': product,
        'category': category,
        'cart_total': cart_total
    })

def user_signup(request) :
    return render(request, 'Sign_up.html')

def user_signin(request) :
    return render(request, 'Sign_in.html')


def save_registration(request):
    if request.method == "POST":
        name = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirmPassword")

        user = RegistrationDb(
            Name=name,
            Email=email,
            Password=password,
            Confirm_Password=confirm_password
        )

        if RegistrationDb.objects.filter(Name=name).exists():
            messages.warning(request, "User already exists!")
            return redirect(user_signup)
        elif RegistrationDb.objects.filter(Email=email).exists():
            messages.warning(request, "Email Id already exists!")
            return redirect(user_signup)
        else:
            user.save()
            messages.success(request, "Registration successful! Please log in.")
            return redirect(user_login)

    return redirect('user_registration')

def user_login(request):
    if request.method == "POST":
        name = request.POST.get("username")
        password = request.POST.get("password")

        if RegistrationDb.objects.filter(Name=name, Password=password).exists():
            request.session['Name'] = name
            request.session['Password'] = password
            messages.success(request, "Login successful. Welcome to ElectroMart!")
            return redirect(home_page)
        else:
            messages.error(request, "Invalid username or password")
            return redirect(user_signin)

    return redirect(user_signin)

def user_logout(request):
    request.session.flush()
    messages.success(request, "You have been logged out successfully")
    return redirect(home_page)

def save_contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        contact = request.POST.get('contact')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        ContactDb.objects.create(
            Name=name,
            Contact=contact,
            Subject=subject,
            Message=message
        )
        return redirect('contact_page')

    return render(request, 'Contact_us.html')

def contact_page(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        contact = request.POST.get('contact')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        ContactDb.objects.create(
            Name=name,
            Contact=contact,
            Subject=subject,
            Message=message
        )
        return redirect('contact_page')

    return render(request, 'Contact_us.html')

def add_cart(request):

    if request.method == "POST":
        username = request.session.get('Name')
        product = request.POST.get('product')
        quantity = int(request.POST.get('quantity'))
        price = float(request.POST.get('price'))

        total_price = quantity * price

        CartDb.objects.create(
            Username=username,
            Product=product,
            Quantity=quantity,
            TotalPrice=total_price
        )

        return redirect('add_cart')

    uname = request.session.get('Name')

    cart_items = CartDb.objects.filter(Username=uname)

    cart_total = cart_items.count() if uname else 0

    sub_total = sum(i.TotalPrice for i in cart_items)

    # delivery logic
    delivery_charge = 50 if sub_total > 500 else 100

    total_amount = sub_total + delivery_charge
    category = Category.objects.all()
    return render(request, 'Add_to_cart.html', {'category': category,
        'cart_items': cart_items,
        'cart_total': cart_total,
        'subtotal': sub_total,
        'delivery_charge': delivery_charge,
        'total': total_amount
    })


def save_cart(request):
    if request.method == "POST":
        product_name = request.POST.get('productname')
        qty = int(request.POST.get('quantity'))
        price = float(request.POST.get('price'))
        total = float(request.POST.get('total'))

        uname = request.session.get('Name')
        if not uname:
            messages.warning(request, "You must be logged in to add to cart.")
            return redirect('login')

        product = Product.objects.filter(name=product_name).first()
        img = product.product_image if product else None

        obj = CartDb(
            Username=uname,
            ProductName=product_name,
            Quantity=qty,
            Price=price,
            TotalPrice=total,
            Product_Image=img
        )
        obj.save()

        messages.success(request, "Item added to cart successfully!")
        return redirect('add_cart')

    return redirect('home_page')


def view_cart(request):
    uname = request.session.get('Name')

    if not uname:
        messages.warning(request, "You need to log in to view your cart.")
        return redirect('login')

    cart_items = CartDb.objects.filter(Username=uname)

    total_cart_amount = sum(item.TotalPrice for item in cart_items)

    return render(request, 'Add_to_cart.html', {
        'cart_items': cart_items,
        'total_cart_amount': total_cart_amount
    })


def remove_cart_item(request, item_id):
    uname = request.session.get('Name')

    if not uname:
        messages.warning(request, "You must be logged in.")
        return redirect('login')

    try:
        item = CartDb.objects.get(id=item_id, Username=uname)
        item.delete()
        messages.success(request, "Item removed from cart.")
    except CartDb.DoesNotExist:
        messages.error(request, "Item not found.")

    return redirect('add_cart')

def checkout(request):
    uname = request.session.get('Name')
    cart_items = CartDb.objects.filter(Username=uname)

    cart_total = cart_items.count()

    sub_total = sum(i.TotalPrice for i in cart_items)
    delivery_charge = 50 if sub_total > 500 else 100
    total_amount = sub_total + delivery_charge

    return render(request, 'Checkout.html', {
        'cart_items': cart_items,
        'cart_total': cart_total,
        'subtotal': sub_total,
        'delivery_charge': delivery_charge,
        'total': total_amount
    })

def checkout_save(request):
    if request.method == 'POST':
        CheckoutDb.objects.create(
            First_Name=request.POST.get('first_name'),
            Last_Name=request.POST.get('last_name'),
            Country=request.POST.get('country'),
            Address1=request.POST.get('address1'),
            Address2=request.POST.get('address2'),
            City=request.POST.get('city'),
            Zipcode=request.POST.get('zipcode'),
            Phone=request.POST.get('phone'),
            Email=request.POST.get('email')
        )

    return redirect('payment')

def payment(request):
    uname = request.session.get('Name')
    cart_items = CartDb.objects.filter(Username=uname)

    cart_total = cart_items.count()

    sub_total = sum(i.TotalPrice for i in cart_items)
    delivery_charge = 50 if sub_total > 500 else 100
    total_amount = sub_total + delivery_charge

    customer = CartDb.objects.order_by('-id').first()
    # Get the amount of the specified customer
    payy = sum(i.TotalPrice for i in cart_items)
    amount = int(payy * 100)
    payy_str = str(amount)

    if request.method == "POST":
        order_currency = 'INR'
        client = razorpay.Client(auth=('rzp_test_0ib0jPwwZ7I1lT', 'VjHNO5zKeKxz8PYe7VnzwxMR'))
        payment = client.order.create({'amount': amount, 'currency': order_currency})
        messages.success(request, "Payment successfull!")
    return render(request, 'Payment.html', {
        'cart_items': cart_items,
        'payy_str': payy_str,
        'cart_total': cart_total,
        'subtotal': sub_total,
        'delivery_charge': delivery_charge,
        'total': total_amount
    })


