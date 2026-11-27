from urllib import request

from myapp.models import *

from django.shortcuts import render, redirect, get_object_or_404

from django import forms

from .models import Contact

# Create your views here.

def error(request):
    return render(request, 'error.html')

def details(request):
    return render(request, 'blog-details.html')

def blog(request):
    return render(request, 'blog.html')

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

def show(request):
    all = Contact.objects.all()
    return render(request, 'show.html', {'all': all})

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
    return render(request, 'register.html')

def login_view(request):
    return render(request, 'login.html')
    
