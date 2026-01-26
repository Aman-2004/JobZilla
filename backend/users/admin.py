from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.translation import gettext_lazy as _

from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """
    Custom admin configuration for the User model.

    This gives us a nice interface in Django Admin to:
    - View all users with important fields
    - Filter users by role, status
    - Search users by email, name
    - Create new users with role selection
    """

    # Columns shown in the user list
    list_display = (
        "email",
        "first_name",
        "last_name",
        "role",
        "email_verified",
        "is_active",
        "is_staff",
        "date_joined",
    )

    # Filters in the right sidebar
    list_filter = (
        "role",
        "email_verified",
        "is_active",
        "is_staff",
        "is_superuser",
        "date_joined",
    )

    # Fields that can be searched
    search_fields = ("email", "first_name", "last_name", "phone")

    # Default ordering (newest first)
    ordering = ("-date_joined",)

    # Fields shown when EDITING an existing user
    fieldsets = (
        (None, {"fields": ("email", "password")}),
        (
            _("Personal info"),
            {"fields": ("first_name", "last_name", "phone", "avatar")},
        ),
        (_("Role & Status"), {"fields": ("role", "email_verified")}),
        (
            _("Permissions"),
            {
                "fields": (
                    "is_active",
                    "is_staff",
                    "is_superuser",
                    "groups",
                    "user_permissions",
                ),
            },
        ),
        (_("Important dates"), {"fields": ("last_login", "date_joined")}),
    )

    # Fields shown when CREATING a new user
    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": (
                    "email",
                    "first_name",
                    "last_name",
                    "password1",
                    "password2",
                    "role",
                ),
            },
        ),
    )

    # These fields cannot be edited
    readonly_fields = ("date_joined", "last_login")

    # Custom actions for development
    actions = ["reset_password_to_test123"]

    @admin.action(description='Reset password to "test123"')
    def reset_password_to_test123(self, request, queryset):
        """
        Development helper: Reset selected users' passwords to 'test123'.
        TODO: Remove this action in production!
        """
        for user in queryset:
            user.set_password("test123")
            user.save()
        self.message_user(
            request, f'Reset password for {queryset.count()} user(s) to "test123"'
        )
