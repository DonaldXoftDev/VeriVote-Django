from django import forms


class LoginForm(forms.Form):
    email = forms.EmailField(max_length=255)
    password = forms.CharField(widget=forms.PasswordInput)

    def clean_email(self) -> str:
        return self.cleaned_data['email'].strip().lower()
