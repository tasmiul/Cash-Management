from django.contrib import admin
from .models import UserModel, AddCash, Expense

admin.site.register(UserModel)
admin.site.register(AddCash)
admin.site.register(Expense)
