from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Sum
from .models import Expense, Category, Income
from .forms import ExpenseForm, IncomeForm

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        return render(request, 'registration/login.html', {'error':'Invalid credentials'})
    return render(request, 'registration/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def dashboard(request):
    total_expense = Expense.objects.filter(user=request.user).aggregate(total=Sum('amount'))['total'] or 0
    total_income = Income.objects.filter(user=request.user).aggregate(total=Sum('amount'))['total'] or 0
    balance = total_income - total_expense

    # category-wise
    cats = Category.objects.all()
    cat_labels = []
    cat_values = []
    for c in cats:
        s = Expense.objects.filter(user=request.user, category=c).aggregate(sum=Sum('amount'))['sum'] or 0
        if s:
            cat_labels.append(c.name)
            cat_values.append(float(s))

    # monthly report (group by year-month)
    from django.db.models.functions import ExtractMonth, ExtractYear
    qs = Expense.objects.filter(user=request.user).annotate(month=ExtractMonth('date'), year=ExtractYear('date')).values('year','month').annotate(total=Sum('amount')).order_by('year','month')
    months = []
    month_values = []
    for item in qs:
        months.append(f"{item['year']}-{item['month']}")
        month_values.append(float(item['total']))

    context = {
        'total_expense': float(total_expense),
        'total_income': float(total_income),
        'balance': float(balance),
        'cat_labels': cat_labels,
        'cat_values': cat_values,
        'months': months,
        'month_values': month_values,
    }
    return render(request, 'tracker/dashboard.html', context)

@login_required
def expense_list(request):
    expenses = Expense.objects.filter(user=request.user).order_by('-date')
    return render(request, 'tracker/expense_list.html', {'expenses': expenses})

@login_required
def expense_add(request):
    if request.method == 'POST':
        form = ExpenseForm(request.POST)
        if form.is_valid():
            e = form.save(commit=False)
            e.user = request.user
            e.save()
            return redirect('expense_list')
    else:
        form = ExpenseForm()
    return render(request, 'tracker/expense_form.html', {'form': form, 'title':'Add Expense'})

@login_required
def expense_edit(request, pk):
    e = get_object_or_404(Expense, pk=pk, user=request.user)
    if request.method == 'POST':
        form = ExpenseForm(request.POST, instance=e)
        if form.is_valid():
            form.save()
            return redirect('expense_list')
    else:
        form = ExpenseForm(instance=e)
    return render(request, 'tracker/expense_form.html', {'form': form, 'title':'Edit Expense'})

@login_required
def expense_delete(request, pk):
    e = get_object_or_404(Expense, pk=pk, user=request.user)
    if request.method == 'POST':
        e.delete()
        return redirect('expense_list')
    return render(request, 'tracker/confirm_delete.html', {'object': e})

@login_required
def income_add(request):
    if request.method == 'POST':
        form = IncomeForm(request.POST)
        if form.is_valid():
            inc = form.save(commit=False)
            inc.user = request.user
            inc.save()
            return redirect('dashboard')
    else:
        form = IncomeForm()
    return render(request, 'tracker/income_form.html', {'form': form})


def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            return render(request, 'registration/register.html', {'error': 'Username already exists'})

        user = User.objects.create_user(username=username, password=password)
        return redirect('login')

    return render(request, 'registration/register.html')