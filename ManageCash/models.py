from django.db import models
from django.contrib.auth.models import AbstractUser


class UserModel(AbstractUser):

    def __str__(self):
        return self.username


class AddCash(models.Model):

    user = models.ForeignKey(UserModel, on_delete=models.CASCADE)
    source = models.CharField(max_length=200)
    amount = models.FloatField(null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    datetime = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.source


class Expense(models.Model):

    user = models.ForeignKey(UserModel, on_delete=models.CASCADE)
    description = models.CharField(max_length=200)
    amount = models.FloatField(null=True, blank=True)
    datetime = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.description