from django.contrib import admin
from django.urls import path
from tracker import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # Auth
    path('', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Dashboard
    path('dashboard/', views.dashboard, name='dashboard'),

    # Expense CRUD
    path('expenses/', views.expense_list, name='expense_list'),
    path('expenses/add/', views.expense_add, name='add_expense'),
    path('expenses/<int:pk>/edit/', views.expense_edit, name='expense_edit'),
    path('expenses/<int:pk>/delete/', views.expense_delete, name='expense_delete'),

    # Income
    path('income/add/', views.income_add, name='add_income'),
    path('register/', views.register_view, name='register'),

]
