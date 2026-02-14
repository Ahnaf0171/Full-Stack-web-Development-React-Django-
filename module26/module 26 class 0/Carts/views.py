from django.shortcuts import render, redirect, get_object_or_404
from Products.models import Product
from Carts.models import Cart, CartItem
from django.core.exceptions import ObjectDoesNotExist


# Create your views here.

def _cart_id(request):
    cart = request.session.session_key
    if not cart:
        cart = request.session.create()
    return cart
'''Ei function er naam holo _cart_id — eta e-commerce website e "guest user" (mane login na kora user) 
er jonne unique ID banay jeita diye tar cart identify kora jay.'''

def add_cart(request, product_slug):
    url = request.META.get('HTTP_REFERER')
    product = Product.objects.get(slug = product_slug)
    try:
        cart = Cart.objects.get(cart_id = _cart_id(request))
    except Cart.DoesNotExist:
        cart = Cart.objects.create(cart_id = _cart_id(request))
    cart.save()
    try:
        cart_item = CartItem.objects.get(product = product, cart = cart)
        cart_item.quantity += 1
        cart_item.save()
    except CartItem.DoesNotExist:
        cart_item = CartItem.objects.create(product = product, cart = cart , user= request.user, quantity=1)
        cart_item.save()

    return redirect(url)
'''URL: User je page theke asche, oi page er link ta niye rakho.Later use korbe jate add korar por user ke abar oi 
same page e pathano jay. Example:Tumi ekta shirt page e chilam, oi page theke add to cart press korle 
Toke abar oi shirt page e back niye jabe "Je product er slug pathano hoise (e.g. 'blue-shirt'), oi product ta database 
theke niye aso try: cart = Cart.objects.get(cart_id = _cart_id(request)) "Check koro already cart ase naki 
ei user er (by session id)?"🔑 _cart_id(request) mane je unique ID amra age bujhechilam Tumi prothombar add koro, 
tokhon cart nai → notun cart banabe try:
    cart_item = CartItem.objects.get(product = product, cart = cart)
    cart_item.quantity += 1
    cart_item.save() 👉 Bujhte chaiche:
"Ei cart e oi product already ase?" 📦 Example:Tumi already ekbar blue shirt add korso Ar ebar abar 
add korle just quantity += 1 korbe 📌 Final quantity hobe: 1 → 2 → 3 ... etc.except CartItem.DoesNotExist:
    cart_item = CartItem.objects.create(product = product, cart = cart , user= request.user, quantity=1)
    cart_item.save() 👉 Bujhte chaiche:
“Na thakle ekta notun item create kore cart e add koro.”
📦 Example: Tumi prothombar blue-shirt add korso Tai 1 quantity diye notun item add hobe
🧠 Note: Even if user login kore nai, user=request.user thakbe (login thakle user info thakbe, na thakle empty thakbe)
'''
def cart(request, total=0, cart_items = None):
    try: 
        grand_total = 0
        total = 0
        quantity = 0
        if request.user.is_authenticated:
            cart_items  = CartItem.objects.filter(user = request.user, is_active = True)
        else:
            cart = Cart.objects.get(cart_id = _cart_id(request))
            cart_items = CartItem.objects.filter(cart=cart, is_active = True)
        for cart_item in cart_items:
            total +=(cart_item.product.discount_price* cart_item.quantity)
            quantity +=cart_item.quantity
        grand_total = float(total)+ float(6.90)
    except ObjectDoesNotExist:
        pass

    context = {
        'total': total,
        'quantity': quantity,
        'cart_items':cart_items,
        'grand_total': grand_total
    }
    return render(request, 'carts/cart.html', context)

def remove_cart(request, product_slug):
    url = request.META.get('HTTP_REFERER')
    product = get_object_or_404(Product, slug = product_slug)
    try:
        if request.user.is_authenticated:
            cart_item = CartItem.objects.get(product=product, user = request.user)
        else:
            cart = Cart.objects.get(cart_id = _cart_id(request))
            cart_item = CartItem.objects.get(product=product, cart = cart)
        
        if cart_item.quantity > 1 :
            cart_item.quantity = cart_item -1
            cart_item.save()
        else:
            cart_item.delete()
    except:
        pass
    return redirect(url)

def remove_cart_item(request, product_slug):
    url = request.META.get('HTTP_REFERER')
    product = get_object_or_404(Product, slug = product_slug)

    if request.user.is_authenticated:
        cart_item = CartItem.objects.get(product= product, user = request.user)
    else:
        cart = Cart.objects.get(cart_id = _cart_id(request))
        cart_item = CartItem.objects.get(product=product, cart = cart)
    cart_item.delete()
    return redirect(url)