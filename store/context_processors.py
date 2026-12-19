from .models import Cart, Category

def cart_context(request):
    """Add cart count and total to all templates"""
    cart_item_count = 0
    cart_total = 0
    
    try:
        if request.user.is_authenticated:
            cart, _ = Cart.objects.get_or_create(user=request.user)
        else:
            cart_id = request.session.get('cart_id')
            if cart_id:
                cart = Cart.objects.get(cart_id=cart_id)
            else:
                return {'cart_item_count': 0, 'cart_total': 0}
        
        cart_item_count = cart.total_items
        cart_total = cart.total_price
    except (Cart.DoesNotExist, Exception):
        pass
    
    return {
        'cart_item_count': cart_item_count,
        'cart_total': cart_total,
    }

def category_context(request):
    """Add categories to all templates"""
    categories = Category.objects.all()
    return {'categories': categories}

