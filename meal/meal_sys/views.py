from django.shortcuts import render, redirect
from django.utils import timezone
from django.contrib.auth.models import User
from .models import Meal, Availability
from datetime import date

def dashboard(request):
    today = timezone.now().date()

    # Get today's meal
    today_meal = Meal.objects.filter(date=today).first()

    # Default counts
    breakfast_count = 0
    lunch_count = 0
    dinner_count = 0
    availabilities = []

    if today_meal:
        availabilities = Availability.objects.filter(meal=today_meal, user__is_superuser=False)

        breakfast_count = availabilities.filter(breakfast=True).count()
        lunch_count = availabilities.filter(lunch=True).count()
        dinner_count = availabilities.filter(dinner=True).count()

    context = {
        'today_meal': today_meal,
        'breakfast_count': breakfast_count,
        'lunch_count': lunch_count,
        'dinner_count': dinner_count,
        'availabilities': availabilities,
    }

    return render(request, 'dashboard.html', context)

def manage_meal(request):
    if request.method == "POST":
        date = request.POST.get("date")
        breakfast = request.POST.get("breakfast")
        lunch = request.POST.get("lunch")
        dinner = request.POST.get("dinner")

        # create OR update meal for that date
        Meal.objects.update_or_create(
            date=date,
            defaults={
                "breakfast": breakfast,
                "lunch": lunch,
                "dinner": dinner,
            }
        )

        return redirect("dashboard")  # IMPORTANT

    return render(request, "manage_meal.html")

def mark_availability(request):
    users = User.objects.filter(is_superuser=False)
    today = date.today()

    meal = Meal.objects.get(date=today)

    if request.method == "POST":
        for user in users:
            availability, created = Availability.objects.get_or_create(
                user=user,
                meal=meal
            )

            availability.breakfast = bool(request.POST.get(f"breakfast_{user.id}"))
            availability.lunch = bool(request.POST.get(f"lunch_{user.id}"))
            availability.dinner = bool(request.POST.get(f"dinner_{user.id}"))

            availability.save()

        return redirect('dashboard')

    availabilities = Availability.objects.filter(meal=meal)

    return render(request, "student.html", {
        "users": users,
        "availabilities": availabilities
    })