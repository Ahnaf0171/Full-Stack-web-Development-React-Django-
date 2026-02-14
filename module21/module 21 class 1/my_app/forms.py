from django import forms
from .models import Book  # type: ignore

class All_book(forms.ModelForm):
    class Meta:
        model = Book
        fields = ["Book_name", "author", "price"]

    def clean_Book_name(self):  # Move inside the class
        Book_name = self.cleaned_data.get("Book_name")

        if 'x' in Book_name:
            raise forms.ValidationError("Book name cannot contain '@'")  # Validation message

        return Book_name  # Return the cleaned value
