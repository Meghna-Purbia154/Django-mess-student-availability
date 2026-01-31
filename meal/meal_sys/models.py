from django.db import models

class Meal(models.Model):
    date = models.DateField(unique=True)          # Each day has only one menu
    breakfast = models.CharField(max_length=200)  # Breakfast menu
    lunch = models.CharField(max_length=200)      # Lunch menu
    dinner = models.CharField(max_length=200)     # Dinner menu

    def __str__(self):
        return str(self.date)

from django.contrib.auth.models import User

class Availability(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)  # Which student
    meal = models.ForeignKey(Meal, on_delete=models.CASCADE)  # Which day

    breakfast = models.BooleanField(default=False)  # Attending breakfast?
    lunch = models.BooleanField(default=False)      # Attending lunch?
    dinner = models.BooleanField(default=False)     # Attending dinner?

    def __str__(self):
        return f"{self.user.username} - {self.meal.date}"