from django.urls import path
from . import views
urlpatterns = [
    path('', views.expense_list, name='expense_list'),
    path('add/', views.expense_add, name='expense_add'),
    path('edit/<int:pk>/', views.expense_edit, name='expense_edit'),
    path('delete/<int:pk>/', views.expense_delete, name='expense_delete'),
    path('income/add/', views.income_add, name='income_add'),
    #  path('add/', views.add_expense, name='add_expense'),
]
