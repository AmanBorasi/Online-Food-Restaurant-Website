from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Product, Order

# ------------------------
# Public Views
# ------------------------
def home(request):
    return render(request, "home.html")

def about_view(request):
    return render(request, 'about.html')

def services_view(request):
    return render(request, 'services.html')

def contact_view(request):
    return render(request, 'contact.html')


# ------------------------
# Menu & Search
# ------------------------

def search_view(request):
    query = request.GET.get('q', '')
    if query:
        results = Product.objects.filter(name__icontains=query)
    else:
        results = Product.objects.all()
    return render(request, 'search.html', {'results': results, 'query': query})


# ------------------------
# Cart & Order
# ------------------------
def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})
    cart[str(product_id)] = cart.get(str(product_id), 0) + 1
    request.session['cart'] = cart
    messages.success(request, 'Item added to cart!')
    return redirect('menu')

def order_view(request):
    cart = request.session.get('cart', {})
    cart_items = []
    total_amount = 0
    for item_id, qty in cart.items():
        product = get_object_or_404(Product, id=item_id)
        cart_items.append({'product': product, 'quantity': qty, 'total_price': product.price * qty})
        total_amount += product.price * qty
    return render(request, 'order.html', {'cart_items': cart_items, 'total_amount': total_amount})

def place_order(request):
    if request.method == 'POST':
        cart = request.session.get('cart', {})
        if not cart:
            messages.error(request, "Cart is empty!")
            return redirect('menu')

        address = request.POST.get('address', '')
        user = request.user if request.user.is_authenticated else None
        order = Order.objects.create(user=user, address=address)

        for item_id, qty in cart.items():
            product = get_object_or_404(Product, id=item_id)
            OrderItem.objects.create(order=order, product=product, quantity=qty)

        request.session['cart'] = {}  # Clear cart
        messages.success(request, "Order placed successfully!")
        return redirect('home')
    return redirect('order')


# ------------------------
# User Authentication
# ------------------------
def signup_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")

        full_name = request.POST.get("full_name")
        father_name = request.POST.get("father_name")
        mother_name = request.POST.get("mother_name")
        date_of_birth = request.POST.get("date_of_birth")
        address = request.POST.get("address")
        contact_number = request.POST.get("contact_number")

        if password1 != password2:
            messages.error(request, "Passwords do not match.")
            return redirect("signup")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect("signup")

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists.")
            return redirect("signup")

        user = User.objects.create_user(username=username, email=email, password=password1)

        Profile.objects.create(
            user=user,
            full_name=full_name,
            father_name=father_name,
            mother_name=mother_name,
            date_of_birth=date_of_birth,
            address=address,
            contact_number=contact_number
        )

        login(request, user)
        messages.success(request, "Account created successfully!")
        return redirect("home")

    return render(request, "signup.html")


def login_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid credentials")
            return redirect('login')
    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


# ------------------------
# Dashboard & Product CRUD
# ------------------------
@login_required
def dashboard(request):
    products = Product.objects.all()
    return render(request, 'dashboard.html', {'products': products})

@login_required
def product_create(request):
    if request.method == "POST":
        name = request.POST['name']
        price = request.POST['price']
        description = request.POST['description']
        Product.objects.create(name=name, price=price, description=description)
        messages.success(request, "Product created successfully!")
        return redirect('dashboard')
    return render(request, 'product_form.html')

@login_required
def product_edit(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == "POST":
        product.name = request.POST['name']
        product.price = request.POST['price']
        product.description = request.POST['description']
        product.save()
        messages.success(request, "Product updated successfully!")
        return redirect('dashboard')
    return render(request, 'product_form.html', {'product': product})

@login_required
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == "POST":
        product.delete()
        messages.success(request, "Product deleted successfully!")
        return redirect('dashboard')
    return render(request, 'confirm_delete.html', {'product': product})


# ------------------------
# Orders List
# ------------------------
@login_required
def order_list(request):
    orders = Order.objects.all().order_by('-order_date')
    return render(request, 'order_list.html', {'orders': orders})

def menu_view(request):
    menu_items = [
        {"dish": "Paneer Butter Masala", "price": 250},
        {"dish": "Dal Makhani", "price": 180},
        {"dish": "Chole Bhature", "price": 150},
        {"dish": "Aloo Gobi", "price": 160},
        {"dish": "Vegetable Biryani", "price": 200},
        {"dish": "Chicken Biryani", "price": 250},
        {"dish": "Mutton Curry", "price": 300},
        {"dish": "Fish Curry", "price": 280},
        {"dish": "Masala Dosa", "price": 120},
        {"dish": "Idli Sambhar", "price": 100},
        {"dish": "Pav Bhaji", "price": 150},
        {"dish": "Vada Pav", "price": 80},
        {"dish": "Rajma Chawal", "price": 160},
        {"dish": "Butter Naan", "price": 40},
        {"dish": "Garlic Naan", "price": 50},
        {"dish": "Rogan Josh", "price": 300},
        {"dish": "Kadai Paneer", "price": 240},
        {"dish": "Malai Kofta", "price": 220},
        {"dish": "Bhindi Masala", "price": 180},
        {"dish": "Baingan Bharta", "price": 170},
        {"dish": "Samosa", "price": 30},
        {"dish": "Paneer Tikka", "price": 200},
        {"dish": "Hakka Noodles", "price": 150},
        {"dish": "Chili Paneer", "price": 220},
        {"dish": "Gulab Jamun", "price": 60},
        {"dish": "Ras Malai", "price": 80},
        {"dish": "Jalebi", "price": 50},
        {"dish": "Lassi", "price": 60},
        {"dish": "Masala Chai", "price": 30},
        {"dish": "Dhokla", "price": 100},
        {"dish": "Kachori", "price": 50},
        {"dish": "Pani Puri", "price": 70},
        {"dish": "Sev Puri", "price": 80},
        {"dish": "Methi Malai Mutter", "price": 210},
        {"dish": "Navratan Korma", "price": 230},
        {"dish": "Paneer Lababdar", "price": 250},
        {"dish": "Tandoori Roti", "price": 35},
        {"dish": "Butter Chicken", "price": 280},
        {"dish": "Egg Curry", "price": 180},
        {"dish": "Mutton Biryani", "price": 320},
        {"dish": "Prawn Masala", "price": 350},
        {"dish": "Vegetable Pulao", "price": 180},
        {"dish": "Chicken Tikka", "price": 260},
        {"dish": "Fish Fry", "price": 280},
        {"dish": "Cheese Naan", "price": 60},
    ]
    return render(request, "menu.html", {"menu_items": menu_items})

def add_order(request):
    if request.method == "POST":
        dish_name = request.POST.get('dish')
        quantity = request.POST.get('quantity')
        name = request.POST.get('name')
        email = request.POST.get('email')
        address = request.POST.get('address')
        payment_mode = request.POST.get('payment_mode')

        # Get product object
        try:
            product = Product.objects.get(dish=dish_name)
        except Product.DoesNotExist:
            messages.error(request, "Selected dish does not exist.")
            return redirect('menu')

        # Create order
        order = Order.objects.create(
            dish=product,
            quantity=quantity,
            name=name,
            email=email,
            address=address,
            payment_mode=payment_mode
        )
        messages.success(request, "Your order has been placed successfully!")
        return redirect('menu')
    else:
        return redirect('menu')
    
def user_login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)

        if user is not None and not user.is_staff:  # only normal users
            login(request, user)
            return redirect("dashboard")
        else:
            return render(request, "login.html", {"error": "Invalid credentials or not a normal user!"})

    return render(request, "login.html")


# Admin Login View
def admin_login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)

        if user is not None and user.is_staff:  # only admins
            login(request, user)
            return redirect("dashboard")
        else:
            return render(request, "admin_login.html", {"error": "Invalid credentials or not an admin!"})

    return render(request, "admin_login.html")


# Dashboard
@login_required
def dashboard_view(request):
    return render(request, "dashboard.html", {"user": request.user})