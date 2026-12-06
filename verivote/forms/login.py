from django import forms


class LoginForm(forms.Form):
    email = forms.EmailField(max_length=255)
    password = forms.CharField(min_length=8, widget=forms.PasswordInput)

    def clean_email(self) -> str:
        return  self.cleaned_data['email'].strip().lower()
