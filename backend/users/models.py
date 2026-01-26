from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.db import models
from django.utils import timezone

from .managers import UserManager


class User(AbstractBaseUser, PermissionsMixin):
    """
    Custom User model for Jobzilla job portal.
    Uses email as the primary identifier instead of username.

    Example usage:
        # Get user by email
        user = User.objects.get(email='john@example.com')

        # Check user role
        if user.is_job_seeker:
            # Show job seeker dashboard
        elif user.is_employer:
            # Show employer dashboard

        # Get full name
        print(user.get_full_name())  # "John Doe"
    """

    class Role(models.TextChoices):
        """
        User roles define what actions a user can perform.

        Example:
            user.role = User.Role.JOB_SEEKER
            user.save()
        """

        JOB_SEEKER = "job_seeker", "Job Seeker"
        EMPLOYER = "employer", "Employer"
        ADMIN = "admin", "Admin"

    # ==================== Primary Identifier ====================
    email = models.EmailField(
        "email address",
        unique=True,
        error_messages={
            "unique": "A user with that email already exists.",
        },
    )

    # ==================== Personal Information ====================
    first_name = models.CharField("first name", max_length=150)
    last_name = models.CharField("last name", max_length=150)
    phone = models.CharField(
        "phone number",
        max_length=20,
        blank=True,  # Optional field
        help_text="Phone number with country code, e.g., +91-9876543210",
    )
    avatar = models.ImageField(
        "profile picture",
        upload_to="avatars/",  # Files stored in media/avatars/
        blank=True,
        null=True,
    )

    # ==================== Role & Status ====================
    role = models.CharField(
        "role",
        max_length=20,
        choices=Role.choices,
        default=Role.JOB_SEEKER,  # New users are job seekers by default
    )
    email_verified = models.BooleanField(
        "email verified",
        default=False,
        help_text="Has the user verified their email address?",
    )

    # ==================== Django Auth Fields ====================
    is_active = models.BooleanField(
        "active",
        default=True,
        help_text="Uncheck this to disable the account instead of deleting.",
    )
    is_staff = models.BooleanField(
        "staff status",
        default=False,
        help_text="Can this user access the admin site?",
    )

    # ==================== Timestamps ====================
    date_joined = models.DateTimeField("date joined", default=timezone.now)
    # Note: last_login is automatically provided by AbstractBaseUser

    # ==================== Manager ====================
    objects = UserManager()

    # ==================== Auth Configuration ====================
    USERNAME_FIELD = "email"  # Use email for login, not username
    REQUIRED_FIELDS = ["first_name", "last_name"]  # Asked during createsuperuser

    class Meta:
        verbose_name = "user"
        verbose_name_plural = "users"
        ordering = ["-date_joined"]  # Newest users first

    def __str__(self):
        """
        String representation of user.

        Example:
            print(user)  # "john@example.com"
        """
        return self.email

    def get_full_name(self):
        """
        Return the first_name plus the last_name, with a space in between.

        Example:
            user.get_full_name()  # "John Doe"
        """
        full_name = f"{self.first_name} {self.last_name}"
        return full_name.strip()

    def get_short_name(self):
        """
        Return the short name for the user.

        Example:
            user.get_short_name()  # "John"
        """
        return self.first_name

    # ==================== Role Helper Properties ====================
    @property
    def is_job_seeker(self):
        """
        Check if user is a job seeker.

        Example:
            if user.is_job_seeker:
                return redirect('job-seeker-dashboard')
        """
        return self.role == self.Role.JOB_SEEKER

    @property
    def is_employer(self):
        """
        Check if user is an employer.

        Example:
            if user.is_employer:
                return redirect('employer-dashboard')
        """
        return self.role == self.Role.EMPLOYER

    @property
    def is_admin(self):
        """
        Check if user is an admin.

        Example:
            if user.is_admin:
                return redirect('admin-dashboard')
        """
        return self.role == self.Role.ADMIN
