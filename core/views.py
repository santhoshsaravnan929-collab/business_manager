from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from datetime import datetime
from collections import defaultdict

from .models import Customer, Booking


def login_view(request):
    if request.method == "POST":
        user = authenticate(
            request,
            username=request.POST.get('username'),
            password=request.POST.get('password')
        )
        if user:
            login(request, user)
            return redirect('/')

    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('/login/')


@login_required
def dashboard(request):
    bookings = Booking.objects.all()

    monthly = defaultdict(int)
    for b in bookings:
        month = b.date.strftime("%b")
        monthly[month] += b.amount

    return render(request, 'dashboard.html', {
        'customers': Customer.objects.count(),
        'bookings': bookings.count(),
        'revenue': sum(monthly.values()),
        'labels': list(monthly.keys()),
        'data': list(monthly.values()),
        'recent': bookings.order_by('-date')[:5],
        'pending': bookings.filter(is_paid=False)
    })


@login_required
def customers(request):
    data = Customer.objects.all()

    if request.method == "POST":
        Customer.objects.create(
            name=request.POST['name'],
            phone=request.POST['phone'],
            email=request.POST['email']
        )
        return redirect('/customers/')

    return render(request, 'customers.html', {'customers': data})


@login_required
def bookings(request):
    bookings = Booking.objects.all()

    if request.method == "POST":
        Booking.objects.create(
            customer_id=request.POST['customer'],
            service=request.POST['service'],
            amount=request.POST['amount'],
            is_paid=request.POST.get('is_paid') == 'on',
            date=datetime.now()
        )
        return redirect('/bookings/')

    return render(request, 'bookings.html', {
        'bookings': bookings,
        'customers': Customer.objects.all()
    })


@login_required
def analytics(request):
    bookings = Booking.objects.all()

    monthly = defaultdict(int)
    for b in bookings:
        month = b.date.strftime("%b")
        monthly[month] += b.amount

    return render(request, 'analytics.html', {
        'labels': list(monthly.keys()),
        'data': list(monthly.values())
    })
