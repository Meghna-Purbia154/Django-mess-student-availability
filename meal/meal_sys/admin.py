from django.contrib import admin
from .models import Meal, Availability

# Show Meal in admin
@admin.register(Meal)
class MealAdmin(admin.ModelAdmin):
    list_display = ('date', 'breakfast', 'lunch', 'dinner')  # Columns to show
    list_filter = ('date',)                                   # Filter by date
    search_fields = ('breakfast', 'lunch', 'dinner')          # Search meals

# Show Availability in admin
@admin.register(Availability)
class AvailabilityAdmin(admin.ModelAdmin):
    list_display = ('user', 'meal', 'breakfast', 'lunch', 'dinner')  # Columns
    list_filter = ('meal',)                                           # Filter by day
    search_fields = ('user__username',)                                # Search by student
