from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import CustomUser


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):

    # Display in Admin Panel
    list_display = (
        'id',
        'username',
        'email',
        'role',
        'is_staff',
        'is_active',
    )

    # Sidebar Filters
    list_filter = (
        'role',
        'is_staff',
        'is_active',
    )

    # Search Bar
    search_fields = (
        'username',
        'email',
    )

    ordering = ('id',)

    # User Detail Page
    fieldsets = UserAdmin.fieldsets + (

        ('Custom Fields', {

            'fields': (
                'role',
                'profile_pic',
            )

        }),

    )

    # Create User Page
    add_fieldsets = UserAdmin.add_fieldsets + (

        ('Custom Fields', {

            'fields': (
                'role',
                'profile_pic',
            )

        }),

    )