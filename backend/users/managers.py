from django.contrib.auth.models import BaseUserManager


class UserManager(BaseUserManager):
    """
    Custom user manager where email is the unique identifier as
    for authentication instead of username.
    Because Django's default manager(A manager in Django controls how objects are created) does this:
    User.objects.create_user(username=..., password=...)

    But we want:

    User.objects.create_user(email=..., password=...) #here email is the unique identifier
    So we override the creation logic.
    """

    def create_user(self, email, password=None, **extra_fields):
        """
        Create and save a regular user with the given email and password.

        Example:
            user = User.objects.create_user( whenever aanyone write this use this logic as in model.py written
                email='john@example.com',
                password='securepass123',
                first_name='John',
                last_name='Doe',
                role='job_seeker'
            )
        """
        if not email:
            raise ValueError("The Email field must be set")

        # Normalize email: john@GMAIL.COM -> john@gmail.com
        email = self.normalize_email(email)

        # Set defaults
        extra_fields.setdefault("is_active", True)
        extra_fields.setdefault("is_staff", False)
        extra_fields.setdefault("is_superuser", False)

        user = self.model(email=email, **extra_fields)
        user.set_password(password)  # Hashes the password
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        """
        Create and save a superuser with the given email and password.

        Example:
            python manage.py createsuperuser
            # Prompts for: email, first_name, last_name, password
        """
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)
        extra_fields.setdefault("role", "admin")  # Superusers are always admin

        if extra_fields.get("is_staff") is not True:
            raise ValueError("Superuser must have is_staff=True.")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Superuser must have is_superuser=True.")

        return self.create_user(email, password, **extra_fields)
