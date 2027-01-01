
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import EmergencyContact


class RegisterForm(UserCreationForm):

    username = forms.CharField(
        max_length=30,
        help_text=""
    )

    first_name = forms.CharField(max_length=150)
    last_name = forms.CharField(max_length=150)
    email = forms.EmailField()

    class Meta:
        model = User
        fields = [
            'first_name',
            'last_name',
            'username',
            'email',
            'password1',
            'password2'
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.help_text = ""


class ContactForm(forms.ModelForm):

    class Meta:
        model = EmergencyContact

        fields = [
            'contact_name',
            'relationship',
            'phone_number',
            'email'
        ]

        widgets = {
            'contact_name': forms.TextInput(
                attrs={'placeholder': 'Enter contact name'}
            ),

            'relationship': forms.TextInput(
                attrs={'placeholder': 'Example: Mother, Father, Friend'}
            ),

            'phone_number': forms.TextInput(
                attrs={'placeholder': 'Enter phone number'}
            ),

            'email': forms.EmailInput(
                attrs={'placeholder': 'Enter email address'}
            ),
        }
