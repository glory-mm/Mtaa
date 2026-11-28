from urllib import request

from myapp.models import *

from django.shortcuts import render, redirect, get_object_or_404

from django import forms

from .models import Contact

# Authentication imports
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import PermissionDenied
from functools import wraps


# Create your views here.

def admin_required(view_func):
    @login_required(login_url='login')
    @wraps(view_func)
    def wrapped(request, *args, **kwargs):
        if not (request.user.is_staff or request.user.is_superuser):
            raise PermissionDenied
        return view_func(request, *args, **kwargs)
    return wrapped


def error(request):
    return render(request, 'error.html')

def details(request):
    return render(request, 'blog-details.html')

def blog(request):
    return render(request, 'blog.html')

@admin_required
def delete(request, id):
    deleteappointment = Contact.objects.get(id=id)
    deleteappointment.delete()
    return redirect('/show')

def index(request):
    
    if request.method == 'POST':
        mycontact = Contact(  
                name=request.POST.get('name'),
                email=request.POST.get('email'),
                subject=request.POST.get('subject'),
                message=request.POST.get('message'),
        )
        mycontact.save()
        return redirect('/')
    
    else:
        return render(request, 'index.html')

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'subject': forms.TextInput(attrs={'class': 'form-control'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }

@admin_required
def add_contact(request):
    # 2. Create an EMPTY form on GET request
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('show') # Ensure 'show' is the correct name in urls.py
    else:
        form = ContactForm()  # <--- This guarantees it is a Form, not a DB object!
        
    # 3. Explicitly pass the form in the context dictionary
    context = {
        'form': form
    }
    return render(request, 'add_contact.html', context)

@admin_required
def show(request):
    all = Contact.objects.all()
    return render(request, 'show.html', {'all': all})

@admin_required
def edit(request, id):
    contactinfo = Contact.objects.get(id=id)
    if request.method == 'POST':
        contactinfo.name = request.POST.get('name')
        contactinfo.email = request.POST.get('email')
        contactinfo.subject = request.POST.get('subject')
        contactinfo.message = request.POST.get('message')
        contactinfo.save()
        return redirect('/show')
    return render(request, 'edit.html', {'contactinfo': contactinfo})

def portfolio(request):
    return render(request, 'portfolio-details.html')

def service(request):
    return render(request, 'service-details.html')

def starter(request):
    return render(request, 'starter-page.html')

@admin_required
def edit(request, id):
    contactinfo = Contact.objects.get(id=id)
    if request.method == 'POST':
        contactinfo.name = request.POST.get('name')
        contactinfo.email = request.POST.get('email')
        contactinfo.subject = request.POST.get('subject')
        contactinfo.message = request.POST.get('message')
        contactinfo.save()
        return redirect('/show')
    else:
        return render(request, 'edit.html', {'contactinfo': contactinfo})
    
def register(request):
    form = UserCreationForm(
        request.POST if request.method == 'POST' else None
    )
    if request.method == 'POST':
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully. Please log in.")
            return redirect('login')
    return render(request, 'register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username', '')
        password = request.POST.get('password', '')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            if user.is_staff or user.is_superuser:
                return redirect('show')
            return redirect('index')
        else:
            messages.error(request, "Invalid username or password")
    return render(request, 'login.html')
    
