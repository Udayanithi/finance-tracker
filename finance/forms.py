from django import forms
from .models import Transaction, Category

class TransactionForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ['title', 'amount', 'type', 'category', 'date']

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name']