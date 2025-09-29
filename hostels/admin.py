from django.contrib import admin
from .models import Hostel, Facility, FoodMenu

class FacilityInline(admin.TabularInline):
    model = Facility
    extra = 1

class FoodMenuInline(admin.TabularInline):
    model = FoodMenu
    extra = 1

@admin.register(Hostel)
class HostelAdmin(admin.ModelAdmin):
    list_display = ("name", "city", "rent_per_month", "rooms_available", "ac_price", "self_cooking")
    inlines = [FacilityInline, FoodMenuInline]

admin.site.register(Facility)
admin.site.register(FoodMenu)
