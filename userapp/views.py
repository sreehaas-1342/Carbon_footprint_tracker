from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from adminapp.models import Login, User, Student
from django.urls import path

def usersignup(request):

    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")  # Storing without hashing (not recommended)
        full_name = request.POST.get("full_name")
        phone = request.POST.get("phone")
        address = request.POST.get("address")
        country = request.POST.get("country")  # New field
        diet = request.POST.get("diet")
        transport_mode = request.POST.get("transport_mode")
        house_type = request.POST.get("house_type")
        work_study_mode = request.POST.get("work_study_mode")  
        fuel_type = request.POST.get("fuel_type")  

        # Check if username or email already exists
        if Login.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
            return render(request, "user/signup.html")

        if Login.objects.filter(email=email).exists():
            messages.error(request, "Email already exists!")
            return render(request, "user/signup.html")

        # Save user credentials in Login table
        login_entry = Login.objects.create(
            username=username, 
            email=email, 
            password=password  # WARNING: Storing plain text passwords is risky!
        )

        # Save user details in User table
        user_entry = User.objects.create(
            login=login_entry,
            full_name=full_name,
            phone=phone,
            address=address,
            country=country,  
            diet=diet,
            transport_mode=transport_mode,
            house_type=house_type,
            work_study_mode=work_study_mode,  # New field
            fuel_type=fuel_type  # New field
        )

        messages.success(request, "Account created successfully! Please log in.")
        return redirect('login')

    return render(request, "user/signup.html")
def userhome(request):
    user_id = request.session.get("user_id")
    if not user_id:
        return redirect("login")  # Redirect if not logged in

    user_details = User.objects.get(login_id=user_id)  # Fetch user details
    return render(request, 'user/home.html', {'title': 'User Home', 'user': user_details})
def carbonfootprint(request):
    if request.method == "POST":
        user_id = request.session.get("user_id")
        if not user_id:
            messages.error(request, "You must be logged in to update details.")
            return redirect("login")
        
        login_instance = Login.objects.filter(id=user_id).first()
        user_profile = User.objects.filter(login=login_instance).first()
        
        if not user_profile:
            messages.error(request, "Invalid user session or user profile not found.")
            return redirect("login")

        user_profile.food_waste_kg_per_week = float(request.POST.get("food_waste", 0) or 0.0)
        user_profile.electricity_usage_kwh = float(request.POST.get("electricity_usage", 0) or 0.0)
        user_profile.water_usage_liters_per_day = float(request.POST.get("water_usage", 0) or 0.0)
        user_profile.plastic_waste_kg_per_month = float(request.POST.get("plastic_waste", 0) or 0.0)

        user_profile.travel_frequency = request.POST.get("travel_frequency", "")
        user_profile.energy_source = request.POST.get("energy_source", "")
        user_profile.compost_usage = request.POST.get("compost_usage", "")
        user_profile.recycling_habit = request.POST.get("recycling_habit", "")
        user_profile.solar_panel_installed = request.POST.get("solar_panel") == "on"
        
        user_profile.save()
        messages.success(request, "Your carbon footprint details have been updated successfully!")
        return redirect("userhome")
    
    return render(request, "user/questons.html")
def viewalldetails(request):
    user_id = request.session.get("user_id")
    user = User.objects.filter(login_id=user_id).first()
    return render(request, "user/viewalldetails.html", {"user": user})

def viewcarbonresult(request):
    user_id = request.session.get("user_id")
    if not user_id:
        messages.error(request, "You must be logged in to view the carbon footprint results.")
        return redirect("login")
    
    user = User.objects.filter(login_id=user_id).first()
    if not user:
        messages.error(request, "User details not found.")
        return redirect("userhome")
    
    return render(request, 'user/carbonresult.html', {'user': user})


def calculate_carbon(request):
    user_id = request.session.get("user_id")
    if not user_id:
        messages.error(request, "You must be logged in to calculate the carbon footprint.")
        return redirect("login")

    user = User.objects.filter(login_id=user_id).first()
    if not user:
        messages.error(request, "User details not found.")
        return redirect("userhome")

    diet_impact = {'Vegetarian': 1.8, 'Non-Vegetarian': 3.5, 'Vegan': 1.5, 'Pescatarian': 2.2}
    F_d = diet_impact.get(user.diet, 1.8) + ((user.food_waste_kg_per_week * 2.5 * 52) / 1000)
    
    transport_impact = {'walk': 0, 'bicycle': 0, 'scooter': 0.08, 'car': 0.25 if user.fuel_type != 'Electric' else 0.06,
                        'public_transport': 0.1, 'electric_vehicle': 0.06}
    T = transport_impact.get(user.transport_mode, 0) * 6
    flight_emission = 0.2
    T += flight_emission * (3 if user.travel_frequency == 'Frequent' else 1 if user.travel_frequency == 'Occasionally' else 0)

    E = (user.electricity_usage_kwh * 0.85) / 1000 + (user.water_usage_liters_per_day * 0.0003 * 365) / 1000
    
    W = (user.plastic_waste_kg_per_month * 6 * 12) / 1000
    W *= 0.8 if user.recycling_habit == 'Full' else 0.9 if user.recycling_habit == 'Some' else 1
    W -= 0.15 if user.compost_usage == 'Always' else 0.05 if user.compost_usage == 'Sometimes' else 0
    W = max(W, 0)
    
    S = 1.5 if user.solar_panel_installed else 0
    footprint_score = round((F_d + T + E + W) - S, 2)

    # Debug print statements to check calculation
    print("=== DEBUG: Carbon Footprint Calculation ===")
    print(f"Food Waste Impact (F_d): {F_d}")
    print(f"Transport Impact (T): {T}")
    print(f"Electricity & Water Impact (E): {E}")
    print(f"Waste Impact (W): {W}")
    print(f"Solar Panel Reduction (S): {S}")
    print(f"Final Carbon Footprint Score: {footprint_score}")

    user.footprint_score = footprint_score
    user.save()
    
    return redirect('viewcarbonresult')


def viewcarbonreview(request):
    # Fetch the logged-in user's data from the database using session user_id
    user_id = request.session.get("user_id")
    user = User.objects.filter(login_id=user_id).first()

    if not user:
        return render(request, "userapp/carbon_review.html", {"error": "User not found."})

    # Build a dictionary of user data using the correct model field names
    user_data = {
        "food_waste": user.food_waste_kg_per_week,         # Food waste per week (kg)
        "electricity_usage": user.electricity_usage_kwh,      # Electricity usage in kWh
        "water_usage": user.water_usage_liters_per_day,       # Water usage in liters per day
        "plastic_waste": user.plastic_waste_kg_per_month,     # Plastic waste per month (kg)
        "travel_frequency": user.travel_frequency,
        "recycling_habit": user.recycling_habit,
        "solar_panel_installed": user.solar_panel_installed,
    }

    # Calculate excess values using standard limits
    excess_values = {
        "food_waste_excess": max(user_data["food_waste"] - 5, 0),            # Normal: ≤ 5 kg/week
        "electricity_excess": max(user_data["electricity_usage"] - 1000, 0),     # Normal: ≤ 1000 kWh
        "water_excess": max(user_data["water_usage"] - 300, 0),                  # Normal: ≤ 300 liters/day
        "plastic_excess": max(user_data["plastic_waste"] - 5, 0),                # Normal: ≤ 5 kg/month
    }

    # Generate personalized tips based on excess and good performance
    tips = []
    if excess_values["food_waste_excess"] > 0:
        tips.append("Plan meals to reduce food waste.")
    else:
        tips.append("Great job! Keep minimizing food waste.")

    if excess_values["electricity_excess"] > 0:
        tips.append("Use energy-efficient appliances and switch to solar energy.")
    else:
        tips.append("Excellent energy usage—keep using renewable sources!")

    if excess_values["water_excess"] > 0:
        tips.append("Install water-saving fixtures like low-flow taps.")
    else:
        tips.append("Your water usage is already very low—well done!")

    if excess_values["plastic_excess"] > 0:
        tips.append("Carry reusable shopping bags to avoid plastic waste.")
    else:
        tips.append("You're already minimizing plastic waste—great job!")

    # Additional recommendations based on user habits
    if user_data["travel_frequency"] == "Frequent":
        tips.append("Consider reducing air travel or choosing eco-friendly travel options.")
    if user_data["recycling_habit"] == "None":
        tips.append("Start recycling plastic, paper, and metal to minimize landfill waste.")
    if not user_data["solar_panel_installed"]:
        tips.append("Switching to solar energy can help lower your footprint.")

    # Pass the collected data to the template
    context = {
        "user": user_data,
        "excess": excess_values,
        "tips": tips
    }
    return render(request, "user/carbon_review.html", context)
def save_student_details(request):
    if request.method == "POST":
        user_id = request.session.get("user_id")  # Get user ID from session
        if not user_id:
            messages.error(request, "You must be logged in to submit student details.")
            return redirect("login")

        # Fetch the Login instance (if using a custom authentication model)
        login_instance = Login.objects.filter(id=user_id).first()
        if not login_instance:
            messages.error(request, "Invalid session. Please log in again.")
            return redirect("login")

        # Fetch the User profile associated with this login
        user_profile = User.objects.filter(login=login_instance).first()
        if not user_profile:
            messages.error(request, "User profile not found.")
            return redirect("login")

        # Create a new Student entry
        student = Student.objects.create(
            user=user_profile,  # Assign user from session
            daily_travel_distance_km=request.POST.get("daily_travel_distance_km") or None,
            screen_time_hours_per_day=request.POST.get("screen_time_hours_per_day") or None,
            num_devices_owned=request.POST.get("num_devices_owned") or None,
            snacks_frequency_per_week=request.POST.get("snacks_frequency_per_week") or None,
            notebook_pages_used_per_month=request.POST.get("notebook_pages_used_per_month") or None,
            printing_frequency_per_month=request.POST.get("printing_frequency_per_month") or None,
            sports_activity_hours_per_week=request.POST.get("sports_activity_hours_per_week") or None,
            lab_hours_per_week=request.POST.get("lab_hours_per_week") or None,
            lunch_waste_per_week_kg=request.POST.get("lunch_waste_per_week_kg") or None,
            plastic_bottle_usage_per_week=request.POST.get("plastic_bottle_usage_per_week") or None,
            eco_activities_participation=request.POST.get("eco_activities_participation") == "True",
            eco_badge_points=request.POST.get("eco_badge_points") or None,
        )

        messages.success(request, "Student details saved successfully!")
        return redirect("userhome")  # Redirect to form page

    return render(request, "user/student_form.html")

def view_student_details(request):
    user_id = request.session.get("user_id")
    if not user_id:
        return redirect("login")

    students = Student.objects.filter(user__login__id=user_id)  # Fetching all student details

    return render(request, "user/view_student_details.html", {"students": students})

# Create your views here.

def student_carbon_footprint(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    # Carbon footprint calculations
    transport_emission = 0 if student.transport_mode.lower() == "walk" else student.daily_travel_distance_km * 0.2

    screen_time_emission = student.screen_time_hours_per_day * 0.06 * 7
    food_waste_emission = student.lunch_waste_per_week_kg * 2.5

    plastic_bottle_emission = student.plastic_bottle_usage_per_week * 0.1

    eco_bonus = -2 if student.eco_activities_participation else 0  # Reduce footprint if eco-friendly

    total_footprint = transport_emission + screen_time_emission + food_waste_emission + plastic_bottle_emission + eco_bonus

    # Determine the message
    if total_footprint <= 3:
        message = "🌿 Great job! Keep up your eco-friendly habits!"
    elif total_footprint <= 6:
        message = "⚠️ You're doing okay! Try reducing screen time and food waste."
    else:
        message = "❗ Your carbon footprint is high! Consider walking/cycling more and reducing waste."

    return render(request, "user/studentcarbonfootprint.html", {
        "student": student,
        "total_footprint": total_footprint,
        "message": message
    })