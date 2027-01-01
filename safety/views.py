from .forms import RegisterForm, ContactForm
from .models import EmergencyContact
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import RegisterForm


def home(request):
    return render(request, 'safety/home.html')


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Registration successful! Please login.'
            )
            return redirect('login')
    else:
        form = RegisterForm()

    return render(request, 'safety/register.html', {'form': form})
    from django.contrib.auth.decorators import login_required


@login_required
def dashboard(request):
    return render(request, 'safety/dashboard.html')


@login_required
def add_contact(request):

    if request.method == 'POST':
        form = ContactForm(request.POST)

        if form.is_valid():
            contact = form.save(commit=False)
            contact.user = request.user
            contact.save()

            messages.success(
                request,
                'Emergency contact added successfully!'
            )

            return redirect('dashboard')

    else:
        form = ContactForm()

    return render(
        request,
        'safety/add_contact.html',
        {'form': form}
    )

@login_required
def view_contacts(request):

    contacts = EmergencyContact.objects.filter(
        user=request.user
    )

    return render(
        request,
        'safety/view_contacts.html',
        {'contacts': contacts}
    )
