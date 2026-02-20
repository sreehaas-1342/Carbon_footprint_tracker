from django.db import models

# Create your models here.
from django.db import models

class Login(models.Model): 
    username = models.CharField(max_length=100, unique=True, blank=True, null=True)  # For admin
    email = models.EmailField(unique=True, blank=True, null=True)  # For users
    password = models.CharField(max_length=255)  
    is_admin = models.BooleanField(default=False)  # Identify admin accounts

    def __str__(self):
        return self.username if self.is_admin else self.email



class User(models.Model):
    login = models.OneToOneField(Login, on_delete=models.CASCADE)  # Link to Login
    full_name = models.CharField(max_length=150)
    phone = models.CharField(max_length=15, blank=True, null=True)
    address = models.TextField(blank=True, null=True)

    # 🌱 General Information
    country = models.CharField(max_length=255, default="India")

    # 🥗 Diet & Food Consumption  
    DIET_CHOICES = [
        ('Vegetarian', 'Vegetarian'),
        ('Non-Vegetarian', 'Non-Vegetarian'),
        ('Vegan', 'Vegan'),
        ('Pescatarian', 'Pescatarian'),
    ]
    diet = models.CharField(max_length=50, choices=DIET_CHOICES, default="Vegetarian")
    
    food_waste_kg_per_week = models.FloatField(default=0.0)  # Amount of food wasted per week (kg)
    
    # 🚗 Transport & Travel
    TRANSPORT_CHOICES = [
        ('walk', 'Walking'),
        ('bicycle', 'Bicycle'),
        ('scooter', 'Scooter'),
        ('car', 'Car'),
        ('public_transport', 'Public Transport'),
        ('electric_vehicle', 'Electric Vehicle'),
    ]
    # first value: stored in database, second value: displayed. 
    transport_mode = models.CharField(max_length=50, choices=TRANSPORT_CHOICES, default="walk")

    fuel_type = models.CharField(
        max_length=50,
        choices=[('Petrol', 'Petrol'), ('Diesel', 'Diesel'), ('Electric', 'Electric')],
        default="Petrol"
    )
    
    travel_frequency = models.CharField(
        max_length=20,
        choices=[
            ('Rarely', 'Rarely (1-2 times a year)'),
            ('Occasionally', 'Occasionally (Every few months)'),
            ('Frequent', 'Frequent (Every month or more)'),
        ],
        default="Occasionally"
    )

    # 🏡 Home & Energy Consumption
    HOUSE_TYPE_CHOICES = [
        ('Apartment', 'Apartment'),
        ('Independent House', 'Independent House'),
        ('Shared Housing', 'Shared Housing'),
    ]
    house_type = models.CharField(max_length=50, choices=HOUSE_TYPE_CHOICES, default="Apartment")

    energy_source = models.CharField(
        max_length=50,
        choices=[
            ('Renewable', 'Renewable (Solar, Wind, Hydro)'),
            ('Non-Renewable', 'Non-Renewable (Coal, Gas, Oil)'),
            ('Mixed', 'Mixed'),
        ],
        default="Mixed"
    )
    
    electricity_usage_kwh = models.FloatField(default=0.0)  # Electricity consumption in kWh

    water_usage_liters_per_day = models.FloatField(default=0.0)  # Water usage in liters per day
    
    # 🛍️ Waste & Recycling Habits
    plastic_waste_kg_per_month = models.FloatField(default=0.0)  # Plastic waste generated per month

    COMPOST_CHOICES = [
        ('Never', 'Never'),
        ('Sometimes', 'Sometimes'),
        ('Always', 'Always'),
    ]
    compost_usage = models.CharField(max_length=20, choices=COMPOST_CHOICES, default="Never")

    RECYCLE_CHOICES = [
        ('None', 'No Recycling'),
        ('Some', 'Some Recycling'),
        ('Full', 'Regularly Recycle Everything'),
    ]
    recycling_habit = models.CharField(max_length=20, choices=RECYCLE_CHOICES, default="None")

    # 💼 Work & Study Mode
    WORK_MODE_CHOICES = [
        ('Remote', 'Remote Work/Study'),
        ('Hybrid', 'Hybrid (Some Remote, Some Office)'),
        ('On-Site', 'On-Site Work/Study'),
    ]
    work_study_mode = models.CharField(max_length=20, choices=WORK_MODE_CHOICES, default="On-Site")

    # 🏆 Carbon Score & Impact
    footprint_score = models.FloatField(default=0.0)  # Calculated Carbon Footprint Score
    solar_panel_installed = models.BooleanField(default=False)  # Use of Solar Energy
    eco_points = models.IntegerField(default=0)  # Gamified reward system for eco-friendly habits

    def __str__(self):
        return self.full_name
class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)  # Link to User model
    
    # 🎓 School Details
    school_name = models.CharField(max_length=255)
    grade = models.CharField(max_length=50)  # e.g., "10th Grade"
    
    # 🚗 School Travel
    SCHOOL_TRANSPORT_CHOICES = [
        ('walk', 'Walking'),
        ('bicycle', 'Bicycle'),
        ('carpool', 'Carpool'),
        ('school_bus', 'School Bus'),
        ('public_transport', 'Public Transport'),
        ('private_vehicle', 'Private Vehicle'),
    ]
    transport_mode = models.CharField(max_length=50, choices=SCHOOL_TRANSPORT_CHOICES, default="walk")
    daily_travel_distance_km = models.FloatField(default=0.0)  # Daily travel distance in km

    # 📱 Gadgets Usage
    
    screen_time_hours_per_day = models.FloatField(default=0.0)  # Screen time in hours
    num_devices_owned = models.IntegerField(default=1)  # Number of devices owned (laptop, phone, tablet)
    electricity_usage_kwh = models.FloatField(default=0.0)  # Device power consumption
    
    # 🍽️ Food Consumption
    FOOD_SOURCE_CHOICES = [
        ('canteen', 'Canteen'),
        ('homemade', 'Homemade'),
        ('mixed', 'Mixed'),
    ]
    food_source = models.CharField(max_length=50, choices=FOOD_SOURCE_CHOICES, default="homemade")
    snacks_frequency_per_week = models.IntegerField(default=0)  # How often they eat snacks (junk food)

    # 📖 Paper Usage
    notebook_pages_used_per_month = models.IntegerField(default=0)  # Approximate pages used
    printing_frequency_per_month = models.IntegerField(default=0)  # Number of printouts taken
    
    # ⚽ Extracurricular Activities
    sports_activity_hours_per_week = models.FloatField(default=0.0)  # Sports/exercise duration
    lab_hours_per_week = models.FloatField(default=0.0)  # Science lab or computer lab usage
    
    # 🌱 Waste Management
    lunch_waste_per_week_kg = models.FloatField(default=0.0)  # Food waste from lunch
    plastic_bottle_usage_per_week = models.IntegerField(default=0)  # Bottles used per week
    #eco activities
    eco_activities_participation = models.BooleanField(default=False)  # Participates in eco-friendly activities
    eco_badge_points = models.IntegerField(default=0)  # Reward points for green habits

    # 🏆 Carbon Score & Impact
    student_footprint_score = models.FloatField(default=0.0)  # Student-specific footprint calculation

    def __str__(self):
        return f"{self.user.full_name} - {self.school_name}"
