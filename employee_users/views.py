from django.shortcuts import render, redirect
import random as rand
import os, sys

# Create your views here.
def index(request):
    employees = [
        {'name': 'Alice', 'role': 'Manager'},
        {'name': 'Bob', 'role': 'Developer'},
    ]
    return render(request, 'index.html', {'employees': employees})


def add_employee(request):
    if request.method == 'POST':
        # simple non-persistent example: read form and redirect
        name = request.POST.get('name')
        role = request.POST.get('role')
        return redirect('index')
    return render(request, 'add_employee.html')

def goleft(request):
    return render(request, 'leftnav.html')