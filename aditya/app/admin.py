from django.contrib import admin

from .models import Booking


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "datetime", "people", "created_at")
    search_fields = ("name", "email", "datetime")
    list_filter = ("created_at",)
