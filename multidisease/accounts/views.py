import random
from django.core.mail import send_mail
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from .models import TempUser
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render


def generate_otp():
    return str(random.randint(100000, 999999))

def signup_page(request):
    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        password = request.POST['password']

        # Delete old TempUser with same email
        TempUser.objects.filter(email=email).delete()

        otp = generate_otp()

        TempUser.objects.create(
            email=email,
            name=name,
            password=password,
            otp=otp
        )

        # Send OTP
        send_mail(
            "Your OTP Verification Code",
            f"Your OTP is {otp}",
            "yourgmail@gmail.com",
            [email],
            fail_silently=False,
        )

        request.session['email'] = email
        return redirect('verify')

    return render(request, 'accounts/signup.html')

def verify_otp(request):
    email = request.session.get('email')

    if email is None:
        return redirect('signup')

    temp = TempUser.objects.get(email=email)

    if request.method == 'POST':
        entered_otp = request.POST['otp']

        if entered_otp == temp.otp:
            # Create real Django user
            user = User.objects.create_user(
                username=temp.name,
                email=temp.email,
                password=temp.password,
                first_name=temp.name
            )
            temp.delete()
            messages.success(request, "Account verified successfully!")
            return redirect('login')

        else:
            messages.error(request, "Wrong OTP!")

    return render(request, 'accounts/verify.html')

def login_page(request):
    if request.method == 'POST':

        username = request.POST.get("username")   # user enters the name used during signup
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid Credentials! Check username and password.")

    return render(request, 'accounts/login.html')


def logout_user(request):
    logout(request)
    return redirect('login')

def dashboard(request):
    return render(request, 'dashboard.html')

def learn_more(request):
    return render(request, "prediction/learn_more.html")