from django.shortcuts import render, redirect
from django.contrib import messages
from adminapp.models import Login, User

def login(request):
    if request.method == "POST":
        identifier = request.POST.get("identifier")  # Can be email or username
        password = request.POST.get("password")

        # Check if user exists (either by username or email)
        user = Login.objects.filter(username=identifier, password=password).first() or \
        Login.objects.filter(email=identifier, password=password).first()
        if user:
            request.session["user_id"] = user.id
            request.session["username"] = user.username
            request.session["is_admin"] = user.is_admin

            if user.is_admin:
                return redirect("dashboard")  # Redirect to admin dashboard
            else:
                return redirect("userhome")  # Redirect to user home page
        else:
            messages.error(request, "Invalid username/email or password.")
    
    return render(request, "adminapp/login.html")  # Render login template


def logout(request):
    request.session.flush()  # Clear session
    return redirect("login")  # Redirect to login page
def dashboard(request):
    if not request.session.get("is_admin"):
        return redirect("login")  # Redirect non-admins
    return render(request, "adminapp/dashboard.html", {'title': 'Admin Dashboard'}) # Admin dashboard page


# Create your views here.
