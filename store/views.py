from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Product, Category, Cart, CartItem, Order, OrderItem
from .forms import CheckoutForm
import json

# Helper: Get or create cart
def get_cart(request):
    cart_id = request.session.get('cart_id')
    if request.user.is_authenticated:
        cart, created = Cart.objects.get_or_create(user=request.user)
    elif cart_id:
        cart, created = Cart.objects.get_or_create(cart_id=cart_id)
    else:
        cart = Cart.objects.create()
        request.session['cart_id'] = str(cart.cart_id)
    return cart

def cart_context(request):
    """Cart context processor for navbar"""
    cart = get_cart(request)
    return {
        'cart_item_count': cart.total_items,
        'cart_total': cart.total_price,
    }

def home(request):
    products = Product.objects.filter(available=True)[:8]
    featured = Product.objects.filter(available=True, featured=True)[:4]
    categories = Category.objects.all()
    return render(request, 'store/home.html', {
        'products': products,
        'featured': featured,
        'categories': categories,
    })

def product_list(request):
    products = Product.objects.filter(available=True)
    categories = Category.objects.all()
    category_slug = request.GET.get('category')
    search_query = request.GET.get('search')

    if category_slug:
        products = products.filter(category__slug=category_slug)
    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) | Q(description__icontains=search_query)
        )

    return render(request, 'store/product_list.html', {
        'products': products,
        'categories': categories,
        'current_category': category_slug,
        'search_query': search_query,
    })

def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, available=True)
    related_products = Product.objects.filter(category=product.category, available=True).exclude(id=product.id)[:4]
    return render(request, 'store/product_detail.html', {
        'product': product,
        'related_products': related_products,
    })

def cart_view(request):
    cart = get_cart(request)
    return render(request, 'store/cart.html', {'cart': cart})

def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id, available=True)
    cart = get_cart(request)
    
    cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product)
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    
    messages.success(request, f"{product.name} added to cart!")
    return redirect(request.META.get('HTTP_REFERER', 'store:product_list'))

def update_cart(request, item_id):
    cart = get_cart(request)
    cart_item = get_object_or_404(CartItem, id=item_id, cart=cart)
    
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 1))
        if quantity > 0 and quantity <= cart_item.product.stock:
            cart_item.quantity = quantity
            cart_item.save()
        else:
            messages.error(request, "Invalid quantity!")
    
    return redirect('store:cart')

def remove_from_cart(request, item_id):
    cart = get_cart(request)
    cart_item = get_object_or_404(CartItem, id=item_id, cart=cart)
    cart_item.delete()
    messages.success(request, "Item removed from cart!")
    return redirect('store:cart')

@login_required
def checkout(request):
    cart = get_cart(request)
    if cart.total_items == 0:
        messages.error(request, "Your cart is empty!")
        return redirect('store:cart')
    
    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            order = Order.objects.create(
                user=request.user,
                full_name=form.cleaned_data['full_name'],
                email=form.cleaned_data['email'],
                phone=form.cleaned_data['phone'],
                address=form.cleaned_data['address'],
                city=form.cleaned_data['city'],
                state=form.cleaned_data['state'],
                zip_code=form.cleaned_data['zip_code'],
                subtotal=cart.total_price,
                shipping=50 if cart.total_price < 500 else 0,
                total=cart.total_price + (50 if cart.total_price < 500 else 0),
            )
            
            for item in cart.items.all():
                OrderItem.objects.create(
                    order=order,
                    product=item.product,
                    product_name=item.product.name,
                    product_price=item.product.price,
                    quantity=item.quantity,
                    total=item.total_price,
                )
                # Reduce stock
                item.product.stock -= item.quantity
                item.product.save()
            
            # Clear cart
            cart.items.all().delete()
            if not request.user.is_authenticated:
                del request.session['cart_id']
            
            messages.success(request, f"Order placed successfully! Order #: {order.order_number}")
            return redirect('store:order_detail', order_id=order.id)
    else:
        form = CheckoutForm()
    
    return render(request, 'store/checkout.html', {
        'form': form,
        'cart': cart,
        'shipping': 50 if cart.total_price < 500 else 0,
        'final_total': cart.total_price + (50 if cart.total_price < 500 else 0),
    })

@login_required
def order_history(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, 'store/order_history.html', {'orders': orders})

@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'store/order_detail.html', {'order': order})

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Account created successfully!")
            return redirect('store:home')
    else:
        form = UserCreationForm()
    return render(request, 'store/auth/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                # Merge guest cart with user cart
                cart_id = request.session.get('cart_id')
                if cart_id:
                    try:
                        guest_cart = Cart.objects.get(cart_id=cart_id)
                        user_cart, _ = Cart.objects.get_or_create(user=request.user)
                        for item in guest_cart.items.all():
                            existing = CartItem.objects.filter(cart=user_cart, product=item.product).first()
                            if existing:
                                existing.quantity += item.quantity
                                existing.save()
                            else:
                                item.cart = user_cart
                                item.save()
                        guest_cart.delete()
                        del request.session['cart_id']
                    except Cart.DoesNotExist:
                        pass
                messages.success(request, f"Welcome back, {username}!")
                return redirect('store:home')
        else:
            messages.error(request, "Invalid username or password!")
    else:
        form = AuthenticationForm()
    return render(request, 'store/auth/login.html', {'form': form})

def logout_view(request):
    logout(request)
    messages.success(request, "You have been logged out!")
    return redirect('store:home')

