from django import forms
from school_app.models import Students

class StudentsForm(forms.ModelForm):
    name = forms.CharField(
        label="Name",
        widget=forms.TextInput(
            attrs={
                "placeholder": "Write Your name here",
                "class": "form-control",
            }
        ),
    )

    id = forms.IntegerField(
        label="Id",
        widget=forms.NumberInput(  # ✅ Correct widget
            attrs={
                "placeholder": "Write Your Id Number",
                "class": "form-control",
            }
        ),
    )

    dept = forms.CharField(
        label="Department",
        widget=forms.TextInput(
            attrs={
                "placeholder": "Department Name",
                "class": "form-control",
            }
        ),
    )

    address = forms.CharField(
        label="Address",
        widget=forms.TextInput(
            attrs={
                "placeholder": "Write your Address here",
                "class": "form-control",
            }
        ),
    )

    phone_number = forms.CharField(
        label="Contact Number",
        widget=forms.TextInput(
            attrs={
                "placeholder": "Mobile Number",
                "class": "form-control",
            }
        ),
    )
    ''' Another way and easy to control
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["name"].label = " Full Name"
        self.fields["name"].widget.attrs.update({""class": "form-control"})
        self.fields["id"].label = "Write your ID"
        self.fields["dept"].label = "Write your department Name"
    '''

    class Meta:
        model = Students
        fields = '__all__'
