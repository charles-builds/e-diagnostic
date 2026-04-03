from django import forms
from .models import *
USER_ROLES= [
    ('Admin', 'Admin'),
    ('labadmin', 'labadmin'),
    ('patient', 'patient'),
    ]
class UserAccountForm(forms.ModelForm):
    class Meta:
        model=UserAccount
        fields=("__all__")
        widgets = {
                'username': forms.TextInput(attrs={
                'class': "form-control",
                'style': 'max-width: 300px;',
                'placeholder': 'UserName'
                }),
                'password': forms.PasswordInput(attrs={
                'class': "form-control",
                'style': 'max-width: 300px;',
                'placeholder': 'Password'
                }),
                # 'role': forms.TextInput(attrs={
                # 'class': "form-control",
                # 'style': 'max-width: 300px;',
                # 'placeholder': 'Role'
                # }),
                'firstname': forms.TextInput(attrs={
                'class': "form-control",
                'style': 'max-width: 300px;',
                'placeholder': 'First Name'
                }),
                'lastname': forms.TextInput(attrs={
                'class': "form-control",
                'style': 'max-width: 300px;',
                'placeholder': 'Last Name'
                }),
                'mobile': forms.NumberInput(attrs={
                'class': "form-control",
                'style': 'max-width: 300px;',
                'placeholder': 'Mobile'
                }),
                'email':forms.EmailInput(attrs={
                'class': "form-control",
                'style': 'max-width: 300px;',
                'placeholder': 'Email'
                })
                }
class LabForm(forms.ModelForm):
    class Meta:
        model=Lab
        fields=("__all__")        
        

class AddtestForm(forms.ModelForm):
    class Meta:
        model=Addtest
        fields=("__all__")

# class LabForm(forms.ModelForm):
#     class Meta:
#         model=Lab
#         fields=("__all__")
# class BookForm(forms.ModelForm):
#     class Meta:
#         model=Book
#         fields=("__all__")

