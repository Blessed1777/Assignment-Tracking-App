from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate, logout
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from assignment.models import Assignment


def register(request):
    if request.method == "POST":
        username = request.POST.get("username").strip()
        email = request.POST.get("email")
        password = request.POST.get("password1")


        if User.objects.filter(username=username).exists():
            return render(request, 'Users/register.html', {'error': 'Username already exists'})


        # create user
        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        messages.success(request, "Account created successfully!")
        return redirect("login")


    return render(request, "Users/register.html")




# --- Login ---
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")


        user = authenticate(request, username=username, password=password)


        if user is not None:
            login(request, user)
            messages.success(request, "Login successful!")
            return redirect("dashboard")
        else:
            # messages.error(request, "Invalid username or password.")
            return render(request, 'Users/login.html', {'error': 'Invalid credentials'})
       
    return render(request, "Users/login.html")


# --- Logout ---
def logout_view(request):
    """Handle logout via POST; simple session flush."""
    if request.method == 'POST':
        request.session.flush()
        return redirect('login')
    return redirect('dashboard')


# --- Dashboard (requires login) ---
@login_required(login_url="login")
def dashboard(request):
    """Display the dashboard with a quick list of upcoming assignments."""
    if not request.user.is_authenticated:
        return+ redirect('login')
   
    assignments = Assignment.objects.filter(created_by=request.user).order_by('deadline')[:5]
    return render(request, "Users/dashboard.html", {'assignments': assignments})
