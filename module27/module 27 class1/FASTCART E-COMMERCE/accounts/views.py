from django.shortcuts import render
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
#from .forms import CustomUserCreationForm, CustomAuthenticationForm, CustomPasswordResetForm, CustomSetPasswordForm, CustomUserChangeForm, UserForm, UserProfileForm
#from .forms import CustomUserRegistrationForm
from .models import CustomUser #,UserProfile
from django.views.decorators.csrf import csrf_exempt
from django .core.mail import EmailMessage
from django.conf import settings

# Create your views here.

#@login_required
def user_dashboard(request):
    user = request.user
    """user_profile, created = UserProfile.objects.get_or_create(user=user)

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
        """

    context = {
        '''"user_form": user_form,
        "profile_form": profile_form,'''
        'user_info': user,
    }
    return render(request, 'accounts/user_dashboard.html', context)

def sign_up(request):
    """if request.method == 'POST':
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
        form = CustomUserRegistrationForm()"""
    return render(request, 'accounts/sign-up.html',)