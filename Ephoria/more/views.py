# Create your views here.
from django.shortcuts import render,redirect
from django.contrib import messages
from more.form import SignUpForm
from django.contrib.auth import authenticate,login,logout
# Create your views here.


def login_user(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, 'You are now logged in.')
            return redirect('homepage')
        else:
            messages.error(request, 'Invalid username or password.')
            return redirect('register')  # Changed from 'register' to 'login'
    else:
        return render(request, 'login.html')
# LOGOUT
def login_out(request):
    logout(request)
    messages.success(request, "Logged out successfully.")
    return redirect('homepage')

# register

def register(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('login')  # Replace with your success URL
    else:
        form = SignUpForm()
    return render(request, 'register.html', {'form': form})


