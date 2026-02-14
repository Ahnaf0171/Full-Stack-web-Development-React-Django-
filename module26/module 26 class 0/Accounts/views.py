from django.shortcuts import render, HttpResponse, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.core.mail import send_mail
from django.core.exceptions import ObjectDoesNotExist
from django.template.loader import render_to_string
from django.contrib.sites.shortcuts import get_current_site
from .forms import CustomUserCreationForm, CustomAuthenticationForm, CustomPasswordResetForm, CustomSetPasswordForm, CustomUserChangeForm, UserForm, UserProfileForm
from .forms import CustomUserRegistrationForm
from .models import CustomUser, UserProfile
from django.views.decorators.csrf import csrf_exempt
from django .core.mail import EmailMessage
from django.conf import settings

# Create your views here.

#user dashboard
# signup
# send verification email
# verify email
# login 
# logout
# password reset
# password reset confirm
# send password reset email
# new password
#profile update 

def home1(request):
    return render(request, 'base.html')

@login_required
def user_dashboard(request):
    user = request.user
    user_profile, created = UserProfile.objects.get_or_create(user=user)

    if request.method == "POST":
        user_form = UserForm(request.POST, instance=user)
        profile_form = UserProfileForm(request.POST, instance=user_profile)
        
        if user_form.is_valid():  
            if profile_form.is_valid():
                user_form.save()
                profile_form.save()
            return redirect('user_dashboard')
    else:
        user_form = UserForm(instance=user)
        profile_form = UserProfileForm(instance=user_profile)

    context = {
        "user_form": user_form,
        "profile_form": profile_form
    }
    return render(request, 'accounts/user_dashboard.html', context)
'''
def signup(request):
    if request.method=="POST":
        full_name = request.POST.get('fullname')
        email = request.POST.get('email')
        password = request.POST.get('password')
        if not full_name or not email or not password:
            messages.error(request, "All fields are required")
            return redirect('signup')
        if CustomUser.objects.filter(email=email).exists():
            messages.error(request, "A User with that email already exists")
            print("Error: A user with that email already exists.\n\n")
            return redirect('signup')
        try:
            user = CustomUser.objects.create_user(username=full_name, email = email, password=password)
            user.is_verified = False
            user.save()

            messages.success(request, "Registration successful. Please verify your email")
            current_site = get_current_site(request)
            verification_link = f"http://{current_site.domain}/accounts/verify/{urlsafe_base64_encode(force_bytes(user.pk))}/{default_token_generator.make_token(user)}"
            send_verification_email(user, verification_link)
            return redirect('login')
        except Exception as e:
            print("Error creating user: {e}")
            messages.error(request, "an error occured while creating the account. Please try again later")
            return redirect('signup') 
    return render(request, 'accounts/sign-up.html')
'''

def sign_up(request):
    if request.method == 'POST':
        form = CustomUserRegistrationForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            if CustomUser.objects.filter(email=email).exists():
                messages.error(request, "A user with that email already exists.")
                return redirect('signup')

            user = form.save(commit=False)
            user.is_verified = False
            user.set_password(form.cleaned_data['password'])  
            user.save()

            # Verification Email Setup
            current_site = get_current_site(request)
            uid = urlsafe_base64_encode(force_bytes(user.pk))
            token = default_token_generator.make_token(user)
            verification_link = f"http://{current_site.domain}/accounts/verify/{urlsafe_base64_encode(force_bytes(user.pk))}/{default_token_generator.make_token(user)}"
            send_verification_email(user, verification_link) 
            messages.success(request, "Registration successful. Please verify your email.")
            return redirect('login')
    else:
        form = CustomUserRegistrationForm()
    return render(request, 'accounts/sign-up.html', {'form': form})

def send_verification_email(user, verification_link):
    email_subject = 'Verify Your Email Address'
    email_body = render_to_string('accounts/verification_email.html')
    {
        'user' : user, 'verification_link' : verification_link
    }
    email = EmailMessage(
        subject = email_subject,
        body = email_body, form_email = settings.DEFAULT_FROM_EMAIL,
        to = [user.email]
    )
    email.content_subtype = 'html'
    email.save()
    
def verify_email(request, uidb64, token):
    try:
        uid = urlsafe_base64_decode(uidb64).decode()
        user = CustomUser.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, CustomUser.DoesNotExist):
        user = None
    
    if user is not None and default_token_generator.check_token(user, token):
        user.is_verified = True
        user.save()
        messages.success(request, 'Your email has been verified successfully.')
        return redirect('login')
    else:
        messages.error(request, 'The verification link is invalid or expired')
        return redirect('signup')

@csrf_exempt
def user_login(request):
    if request.method =="POST":
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = authenticate(request, email=email, password=password)

        if user is not None and user.is_verified:
            login(request, user)
            return redirect('user_dashboard')
    return render(request, 'accounts/login.html') 

@login_required
def user_logout(request):
    logout(request)
    return redirect('home')

def password_reset(request):
    if request.method == "POST":
        email = request.POST.get('email')
        user = None

        try:
            user = CustomUser.objects.get(email = email)
        except CustomUser.DoesNotExist:
            print("user Doest not exists")
            messages.error(request, "User does not exists.")
            return redirect('password_reset')
        if user:
            current_site = get_current_site(request)
            subject = "Reset your Password"
            verification_link = f"http://{current_site.domain}/accounts/password_reset_confirm/{urlsafe_base64_encode(force_bytes(user.pk))}/{default_token_generator.make_token(user)}"
            send_password_reset_email(user, verification_link)
            print("email Sent")
            return redirect('login')
        return render(request, 'accounts/forgot.html')
'''if request.method == "POST":
মানে যদি ইউজার ফর্ম সাবমিট করে (ইমেইল দেয়), তখন নিচের কোড চলবে।
email = request.POST.get('email')
ইউজার যে ইমেইল দিয়ে ফর্ম পূরণ করেছে সেটা নিয়ে রাখা হচ্ছে email নামের ভেরিয়েবলে।
try:
    user = CustomUser.objects.get(email=email)
except CustomUser.DoesNotExist:
এখানে Django চেক করে যে ওই ইমেইল দিয়ে কোনো ইউজার আছে কিনা।
যদি না থাকে, তাহলে error দেখায়:
➡️ "User does not exist."
if user:
যদি ইউজার থাকে তাহলে নিচের কাজগুলো হয়:
✅ current_site = get_current_site(request)
এটা হলো যেই ওয়েবসাইটে তুমি আছো তার ডোমেইন (যেমন www.amarwebsite.com)।
✅ verification_link তৈরি করা হয়
এখানে ইউজারের আইডি এবং একটা টোকেন (গোপন কোড) দিয়ে একটা পাসওয়ার্ড রিসেট লিংক বানানো হয়।
http://amarwebsite.com/accounts/password_reset_confirm/ইউজারআইডি/টোকেন
send_password_reset_email(user, verification_link)
এটা একটা ফাংশন যেটা সেই লিংক সহ ইমেইল পাঠিয়ে দেয় ইউজারকে।
return redirect('login')
সব ঠিকঠাক হলে ইউজারকে login পেইজে পাঠিয়ে দেওয়া হয়।'''
    
def send_password_reset_email(user, verification_link):
    email_subject = 'Reset your Password'
    email_body = render_to_string('accounts/verification_email.html',{
        'user':user, 
        'verification_link': verification_link
    })
    email = EmailMessage(
        subject = email_subject, 
        body = email_body, 
        from_email = settings.DEFAULT_FROM_EMAIL,
        to = [user.email],
    )
    email.content_subtype = 'html'
    email.send()
'''এই send_password_reset_email ফাংশনের কাজ হলো: ইউজারকে ইমেইলের মাধ্যমে একটি পাসওয়ার্ড রিসেট লিংক পাঠানো। 
এই কাজটা সাধারণত তখন করা হয় যখন কেউ "পাসওয়ার্ড ভুলে গেছি" বলে একটি রিকোয়েস্ট করে এবং তার ইমেইল ঠিকঠাক থাকে।
প্রথমে ফাংশনে দুইটা ইনপুট নেয়া হয়: user এবং verification_link। ইউজার মানে যিনি রিকোয়েস্ট করেছেন আর 
verification_link মানে সেই বিশেষ লিংক যেটা ক্লিক করলে পাসওয়ার্ড রিসেট পেইজে নিয়ে যাবে।
এরপর email_subject সেট করা হয় — এটা হলো ইমেইলের টাইটেল বা বিষয়বস্তু, যেমন: "Reset your Password"।
তারপর email_body তৈরি করা হয়। এটা হলো ইমেইলের ভিতরের লেখা বা কন্টেন্ট। এখানে render_to_string ফাংশনের মাধ্যমে 
একটা HTML ফাইল (verification_email.html) ব্যবহার করে ইমেইলের ডিজাইন তৈরি করা হয়, যেখানে ইউজারের নাম ও
 ভেরিফিকেশন লিংক বসিয়ে দেওয়া হয়।
এরপর EmailMessage ক্লাস ব্যবহার করে ইমেইল বানানো হয়। এখানে ইমেইলের বিষয়, বডি, কে পাঠাবে (from_email) এবং 
কাকে পাঠাবে (to) এসব দেওয়া হয়।
একটা গুরুত্বপূর্ণ বিষয় হলো email.content_subtype = 'html' — এর মানে হচ্ছে ইমেইলটা HTML ফরম্যাটে পাঠানো হবে,
 যেন সুন্দর ডিজাইন দেখা যায়।
সবশেষে email.send() দিয়ে ইমেইলটি পাঠানো হয় ইউজারের ইমেইল অ্যাড্রেসে।'''

def password_reset_confirm(request, uidb64, token ):
    try:
        uid = urlsafe_base64_decode(uidb64).decode()
        user = CustomUser.objects.get(pk=uid)

    except(TypeError, ValueError, OverflowError, CustomUser.DoesNotExist):
        user = None
    if user is not None and default_token_generator.check_token(user, token):
        user.is_verified = True 
        user.save()
        return redirect('newpassword')
    else:
        messages.error(request, 'The verification link is invalid or has expired.')
        return redirect('signup') 
'''এই password_reset_confirm ফাংশনের কাজ হলো: যখন একজন ইউজার তার ইমেইলে পাঠানো পাসওয়ার্ড রিসেট লিংকে ক্লিক করে,
তখন তাকে যাচাই (verify) করা হয় এই ফাংশনের মাধ্যমে। অর্থাৎ, লিংকটা ঠিক আছে কি না,
সেটা যাচাই করে পাসওয়ার্ড রিসেট করার সুযোগ দেওয়া হয়।
ফাংশনটি তিনটি ইনপুট নেয়: request, uidb64, এবং token।
uidb64 হলো ইউজারের আইডি যেটা base64 ফরম্যাটে এনকোড করা থাকে (গোপন করার জন্য)।
token হলো একটি সিকিউরিটি কোড (যেটা নিশ্চিত করে যে এই রিসেট লিংকটি আসল ও নির্দিষ্ট সময়ের মধ্যে ব্যবহার করা হচ্ছে)।
প্রথমে ফাংশনে uidb64 ডিকোড করা হয় urlsafe_base64_decode(uidb64).decode() দিয়ে, যেন ইউজারের আসল আইডি পাওয়া যায়।
তারপর ডেটাবেজ থেকে সেই আইডির ভিত্তিতে ইউজার খোঁজা হয়।
যদি কোনো কারণে ইউজার খুঁজে না পাওয়া যায়, তাহলে user = None করে ফেলা হয়।
if user is not None and default_token_generator.check_token(user, token):
এখানে বোঝানো হয়েছে, যদি ইউজার থাকে এবং তার টোকেন সঠিক হয় (মানে এই লিংক সত্যি এবং সময়ের মধ্যে ব্যবহার করা হয়েছে),
তাহলে ইউজারকে ভেরিফাই করা হয়।
user.is_verified = True  
user.save()
এই লাইন দুটো দিয়ে বোঝানো হয় যে ইউজার সফলভাবে যাচাই হয়েছে এবং তাকে verified হিসেবে সেভ করা হয়েছে ডেটাবেজে।
 এরপর ইউজারকে newpassword পেইজে পাঠিয়ে দেওয়া হয় যাতে সে নতুন পাসওয়ার্ড সেট করতে পারে।
কিন্তু যদি ইউজার না থাকে বা টোকেন ভুল হয় বা মেয়াদ শেষ হয়ে যায়, তাহলে একটা error মেসেজ দেখানো হয়:
"The verification link is invalid or has expired."
এবং ইউজারকে আবার signup পেইজে পাঠিয়ে দেওয়া হয়।
ইমেইলের লিংকে ক্লিক করলে ইউজারের আইডি আর টোকেন আসে।
সেগুলো ডিকোড করে ইউজারকে খোঁজা হয়।
যদি টোকেন ঠিক থাকে, তাহলে ইউজারকে যাচাই করা হয় এবং সে পাসওয়ার্ড রিসেট করতে পারে।
ভুল বা মেয়াদোত্তীর্ণ টোকেন হলে error দেখিয়ে signup পেইজে পাঠানো হয়।'''

def new_password(request):
    if request.method == "POST":
        password = request.POST.get('password')
        user = request.user
        user.set_password(password)
        user.save()
        messages.success(request, 'Password updated successfully.')
        return redirect(login)
    return render(request, 'accounts/newpassword.html')

@login_required
def update_profile(request):
    user = request.user
    user_profile = user.userprofile

    if request.method =="POST":
        user.username = request.POST.get('username', user.username)
        user.email = request.POST.get('email', user.email)
        user.save()
        profile_form = UserProfileForm(request.POST, instance=user_profile)
        profile_form.save()
        return redirect('profile') 

    user_info = CustomUser.objects.get(id=user.id)
    context = {
    'user_info':user_info,
    }

    return render(request, 'accounts/user_deshboard.html', context)

