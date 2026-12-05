from django import forms


class RegisterForm(forms.Form):
    organization = forms.CharField(max_length=120)
    email = forms.EmailField(max_length=255)
    password = forms.CharField(min_length=8)

    def clean_email(self) -> str:
        return self.cleaned_data['email'].strip().lower()

