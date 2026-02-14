from django import forms
from .models import CustomUser, UserProfile
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm, PasswordChangeForm,SetPasswordForm, UserChangeForm

class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'password1', 'password2']

class CustomAuthenticationForm(AuthenticationForm):
    class Meta:
        model = CustomUser
        fields = ['username', 'email']

class CustomPasswordResetForm(PasswordChangeForm):
    email = forms.EmailField(required=True)

class CustomSetPasswordForm(SetPasswordForm):
    class Meta:
        model = CustomUser
        fields = ['new_password1', 'new_password2']

class CustomUserChangeForm(UserChangeForm):
    password= None

    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'first_name', 'last_name']

        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            self.fields['username'].widget.attrs.update({'class':'form_control'})
            self.fields['email'].widget.attrs.update({'class':'form_control'})
            self.fields['first_name'].widget.attrs.update({'class':'form_control'})
            self.fields['lats_name'].widget.attrs.update({'class':'form_control'})


from django.contrib.auth import get_user_model

User = get_user_model()

class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'email']

class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['mobile_number', 'address_line_1', 'address_line_2', 'city', 'state', 'country']
    
class CustomUserRegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'password']
