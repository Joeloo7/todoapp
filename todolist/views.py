from django.shortcuts import render, redirect
from django.views import View
from todolist.models import Task
from todolist.forms import TodolistForm
class ViewTask(View):
    def get(self,request):
        t=Task.objects.all()
        form_instance = TodolistForm()
        context={'tasks':t,'forms':form_instance}
        return render(request,'home.html',context)
# Create your views here.
class TaskEnter(View):
    def post(self,request):
        form_instance=TodolistForm(request.POST)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('viewtask')
class DeleteTask(View):
    def get(self,request,id):
        t=Task.objects.get(id=id)
        t.delete()
        return redirect('viewtask')
class EditTask(View):
    def post(self, request, id):
        b = Task.objects.get(id=id)
        form_instance = TodolistForm(request.POST, instance=b)
        if form_instance.is_valid():
            form_instance.save()
        return redirect('viewtask')

    def get(self, request, id):
        b = Task.objects.get(id=id)
        form_instance = TodolistForm(instance=b)
        context = {'form': form_instance}
        return render(request, 'edit.html', context)