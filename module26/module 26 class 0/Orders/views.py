from django.shortcuts import render, redirect
from Accounts.models import UserProfile
from django.http import HttpResponse
from Carts.models import CartItem
import datetime
from .models import Order, OrderProduct
from Products.models import Product
from django.template.loader import render_to_string
from django.core.mail import EmailMessage
from django.conf import settings
import os

# for sslcommerz
from decimal import Decimal
from sslcommerz_python_api import SSLCSession

def place_order(request, total=0, quantity=0):
    current_user = request.user

    try:
        user_profile = UserProfile.objects.get(user=current_user)
    except UserProfile.DoesNotExist:
        return HttpResponse("User profile does not exist.")

    cart_items = CartItem.objects.filter(user=request.user, is_active=True)
    cart_count = cart_items.count()

    if cart_count <= 0:
        return redirect('home')

    total = 0
    grand_total = 0
    for cart_item in cart_items:
        total += cart_item.product.price * cart_item.quantity
        quantity += cart_item.quantity
    grand_total = float(total) + float(6.09)

    if request.method == "POST":
        payment_option = request.POST.get('flexRadioDefault', 'cash')

        try:
            current_date = datetime.date.today().strftime("%Y%m%d")
            order_number = current_date + str(cart_count)
            order = Order.objects.create(
                user=current_user,
                mobile=user_profile.mobile,
                email=current_user.email,
                address_line_1=user_profile.address_line_1,
                address_line_2=user_profile.address_line_2,
                country=user_profile.country,
                state=user_profile.state,
                city=user_profile.city,
                order_note=request.POST.get('order_note', ''),
                order_total=grand_total,
                status='New',
                order_number=order_number,
            )

            for cart_item in cart_items:
                order_product = OrderProduct.objects.create(
                    order=order,
                    product=cart_item.product,
                    quantity=cart_item.quantity,
                    product_price=cart_item.product.price,
                    user=current_user,
                )
                product = Product.objects.get(id=cart_item.product.id)
                if product.stock >= cart_item.quantity:
                    product.stock -= cart_item.quantity
                    product.save()
                else:
                    return HttpResponse(f"Not enough stock available for product: {product.name}")
                cart_item.delete()

            send_order_confirmation_email(current_user, order)

            if payment_option == 'cash':
                return redirect('order_complete')
            elif payment_option == 'sslcommerz':
                return redirect('payment')
            else:
                return redirect('payment')

        except Exception as e:
            return HttpResponse('Error occurred: ' + str(e))

    context = {
        'user': current_user,
        'cart_items': cart_items,
        'grand_total': grand_total,
        'total': total,
    }
    return render(request, 'orders/place_order.html', context)

def payment(request):
    mypayment = SSLCSession(
    sslc_is_sandbox=True,
    sslc_store_id=os.getvenv('sslc_store_id'),
    sslc_store_pass= os.getvenv('sslc_store_pass')
    )

    status_url = request.build_absolute_url('sslc/status')
    
    mypayment.set_urls(
    success_url=status_url,
    fail_url=status_url,
    cancel_url=status_url,
    ipn_url= status_url
    )
    order = Order.objects.filter(user = request.user, is_ordered= False).last()
    
    mypayment.set_product_integration(
    total_amount=Decimal(order.order_total),
    currency='BDT',
    product_category='clothing',
    product_name='demo-product',
    num_of_item=2,
    shipping_method='YES',
    product_profile='None'
    )

    mypayment.set_customer_info(
    name=order.user.username,
    email=order.user.email,
    address1=order.address_line_1,
    address2=order.address_line_2,
    city=order.city, postcode='1207',
    country=order.country,
    phone=order.mobile
    )

    mypayment.set_shipping_info(
    shipping_to='demo customer',
    address='demo address',
    city='Dhaka',
    postcode='1209',
    country='Bangladesh'
    )


    response_data = mypayment.init_payment()

    # You can Print the response data
    print(response_data)
    return HttpResponse('payment initated successfully')


def send_order_confirmation_email(user, order):
    try:
        user_profile = UserProfile.objects.get(user=user)
    except UserProfile.DoesNotExist:
        return HttpResponse('User profile does not exist')

    email_subject = 'Thanks for your Order'
    email_body = render_to_string('orders/order-success.html', {
        'user': user_profile,
        'order': order,
    })

    email = EmailMessage(
        subject=email_subject,
        body=email_body,
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[user.email],
    )
    email.content_subtype = 'html'
    email.send()

def payment_status(request):
    pass
