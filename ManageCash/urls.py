from django.urls import path
from ManageCash.views import *

urlpatterns = [

    path('', loginPage, name='login'),
    path('register/', registerPage, name='register'),
    path('logout/', logoutPage, name='logout'),
    path('dashboard/', dashboardPage, name='dashboard'),
    path('add-cash/', addCashPage, name='addCash'),
    path('add-expense/', addExpensePage, name='addExpense'),
    path('profile/', profilePage, name='profile'),

]