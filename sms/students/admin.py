from django.contrib import admin

from .models import Student


# =========================
# STUDENT ADMIN PANEL
# =========================

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):

    # Table Display

    list_display = (
        'id',
        'full_name',
        'email',
        'phone',
        'roll_number',
        'class_name',
        'gender',
        'created_at',
    )

    # Search Box

    search_fields = (
        'full_name',
        'email',
        'roll_number',
        'phone',
    )

    # Right Side Filters

    list_filter = (
        'class_name',
        'gender',
        'created_at',
    )

    # Default Ordering

    ordering = (
        '-id',
    )

    # Records Per Page

    list_per_page = 10

    # Clickable Fields

    list_display_links = (
        'id',
        'full_name',
    )

    # Readonly Fields

    readonly_fields = (
        'created_at',
    )

    # Field Layout

    fieldsets = (

        ('Student Information', {

            'fields': (

                'full_name',
                'email',
                'phone',
                'roll_number',
                'class_name',
                'gender',
                'dob',
                'profile_pic',
                'address',

            )

        }),

        ('System Information', {

            'fields': (
                'created_at',
            )

        }),

    )