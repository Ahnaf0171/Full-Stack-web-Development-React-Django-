from django import forms
from student import models

class LoginTableForm(forms.ModelForm):
    #password hidden
    password = forms.CharField(widget=forms.PasswordInput())
    class Meta:
        model = models.LoginTable
        fields= '__all__'
        # or  fields= ["username", "password" "picture"]
        labels = {
            'username':"User Name",
            "password":"Password",
            "picture":"Picture"
        }
        help_texts = {
            "password":"Password must be contain a number & capital Alphabet"
        }
