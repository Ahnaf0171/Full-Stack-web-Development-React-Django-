from .models import Cart, CartItem
from .views import _cart_id

def counter(request):
    cart_count = 0 
    if 'admin' in request.path:
        return {}
    else: 
        try:
            cart = Cart.objects.filter(cart_id=_cart_id(request))
            if request.user.is_authenticated:
                cart_items = CartItem.objects.all().filter(user= request.user)
            else:
                cart_items = CartItem.objects.all().filter(cart = cart[:1])
            for cart_item in cart_items:
                cart_count = cart_count + cart_item.quantity
        except Cart.DoesNotExist:
            cart_count = 0
    return  dict(cart_count = cart_count)

'''Ei code ta context_processors.py file er modhe likha hoise, jar kaj holo: prottek page e cart e koyta 
product ase ta automatic dekhano.Context processor mane hocche: sob page e ekta value automatically pathano 
 ekhane oi value hocche cart_count (mane cart e koyta item ase).Tumi ekta e-commerce website e tumi 
 2 ta shirt ar 1 ta pant add koro.Website er kono page e gele cart icon er pashe lekha thake “🛒 3”.
Eta kivabe janto je 3 ta item ase? Ei function ta request nei (mane user je page open korse tar info).
Prothome dhore nicche je cart e kichu nai (0). Jodi admin panel e jai, tokhon cart count lagbe na, tai return {} 
diye firiye dicche.User jodi guest (login na kora) hoy, tahole cart_id diye tar cart ta khujche.
🧠 _cart_id(request) mane unique ekta ID — jar dara bujha jai kon cart ta kothay.
Jodi user login kora thake, tahole database theke oi user er cart item gula niye asche.
Ar jodi login na kora thake, tahole guest er cart er item gula niye asche.Cart er modhe je je item ase tar quantity jog korche:
Example:Shirt – 2 ta Pant – 1 ta👉 Total = 3 Jodi kono cart na thake, tahole count 0 thakbe.
Sheshe, sob page e cart_count dictionary akare pathano hocche. So jekono page e {% if cart_count %} kore use kora jabe.
'''