from django import forms
from django.contrib.auth.password_validation import validate_password

from verivote.models import User


class RegisterForm(forms.Form):
    organization = forms.CharField(max_length=150)
    email = forms.EmailField(max_length=255)
    password = forms.CharField(min_length=8, widget=forms.PasswordInput)

    def clean_email(self) -> str:
        return self.cleaned_data['email'].strip().lower()

    def clean_password(self) -> str:
        password = self.cleaned_data['password']
        validate_password(
            password,
            user=User(
                email=self.cleaned_data.get('email', ''),
                org_name=self.cleaned_data.get('organization', ''),
            ),
        )
        return password

