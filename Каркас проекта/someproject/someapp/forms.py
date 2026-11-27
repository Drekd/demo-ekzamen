from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import UserWithPhone, Request

class UserWithPhoneCreationForm(UserCreationForm):
    class Meta:
        model = UserWithPhone
        fields = ("username", "last_name", "first_name", "birth_date", "email", "phone", "password1", "password2")
        widgets = {
            'birth_date': forms.DateInput(attrs={'type': 'date'}),
        }

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if len(username) < 6:
            raise forms.ValidationError("Логин должен содержать минимум 6 символов.")
            
        if not username.isascii() or not username.isalnum():
            raise forms.ValidationError("Логин должен содержать только латинские буквы и цифры (без пробелов и кириллицы).")
            
        return username

class RequestForm(forms.ModelForm):
    class Meta:
        model = Request
        fields = ('transport', 'start_date', 'payment_method')
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
        }