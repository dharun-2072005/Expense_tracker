from django import forms
from .models import Expense, Income

class ExpenseForm(forms.ModelForm):
    class Meta:
        model = Expense
        fields = ['title','amount','date','category']

class IncomeForm(forms.ModelForm):
    class Meta:
        model = Income
        fields = ['source','amount','date']
