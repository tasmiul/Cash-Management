from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Sum

from .models import *
from .forms import *


def registerPage(request):

    if request.method == "POST":

        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect("register")

        if UserModel.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect("register")

        if UserModel.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")
            return redirect("register")

        UserModel.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(request, "Registration successful")
        return redirect("login")

    return render(request, "auth/register.html")


def loginPage(request):

    if request.method == "POST":

        username_email = request.POST.get("username")
        password = request.POST.get("password")

        if '@' in username_email:
            try:
                user_obj = UserModel.objects.get(email=username_email)
                username = user_obj.username
            except UserModel.DoesNotExist:
                username = username_email
        else:
            username = username_email

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            messages.success(request, "Login successful")
            return redirect("dashboard")

        else:
            messages.error(request, "Invalid username or password")

    return render(request, "auth/login.html")


def logoutPage(request):

    logout(request)
    messages.success(request, "Logged out successfully")
    return redirect("login")


@login_required
def dashboardPage(request):

    total_cash = AddCash.objects.filter(user=request.user).aggregate(total=Sum("amount"))["total"] or 0
    total_expense = Expense.objects.filter(user=request.user).aggregate(total=Sum("amount"))["total"] or 0
    balance = total_cash - total_expense

    context = {
        "total_cash": round(total_cash, 2),
        "total_expense": round(total_expense, 2),
        "balance": round(balance, 2),
    }
    return render(request, "auth/dashboard.html", context)


@login_required
def addCashPage(request):

    form = AddCashForm()

    if request.method == "POST":

        form = AddCashForm(request.POST)

        if form.is_valid():
            cash = form.save(commit=False)
            cash.user = request.user
            cash.save()
            messages.success(request, "Cash added successfully")
            return redirect("dashboard")

    context = {
        "form": form,
        "title": "Add Cash",
        "btn": "Submit",
    }

    return render(request, "base/base-form.html", context)


@login_required
def addExpensePage(request):

    form = ExpenseForm()

    if request.method == "POST":

        form = ExpenseForm(request.POST)

        if form.is_valid():
            expense = form.save(commit=False)
            expense.user = request.user
            expense.save()
            messages.success(request, "Expense added successfully")
            return redirect("dashboard")

    context = {
        "form": form,
        "title": "Add Expense",
        "btn": "Submit",
    }

    return render(request, "base/base-form.html", context)


@login_required
def profilePage(request):

    if request.method == "POST":

        request.user.username = request.POST.get("username", request.user.username)
        request.user.email = request.POST.get("email", request.user.email)
        request.user.save()
        messages.success(request, "Profile updated successfully")
        return redirect("profile")

    context = {
        "user": request.user,
    }
    return render(request, "auth/profile.html", context)