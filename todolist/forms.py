from django.forms import ModelForm
from django import forms
from todolist.models import Task
class TodolistForm(forms.ModelForm):
    class Meta:
        model=Task
        fields='__all__'