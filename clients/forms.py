from django import forms
from .models import Client, Project, Payment

class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ['name', 'email', 'phone', 'company']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'e.g. Rahul Sharma'}),
            'email': forms.EmailInput(attrs={'placeholder': 'e.g. rahul@gmail.com'}),
            'phone': forms.TextInput(attrs={'placeholder': 'e.g. 9876543210'}),
            'company': forms.TextInput(attrs={'placeholder': 'e.g. Tech Solutions Pvt Ltd'}),
        }

class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['client', 'title', 'description', 'deadline', 'budget', 'status']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'e.g. Company Website Redesign'}),
            'description': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Brief about the project...'}),
            'deadline': forms.DateInput(attrs={'type': 'date'}),
            'budget': forms.NumberInput(attrs={'placeholder': 'e.g. 25000'}),
        }

class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ['project', 'amount', 'status']
        widgets = {
            'amount': forms.NumberInput(attrs={'placeholder': 'e.g. 10000'}),
        }