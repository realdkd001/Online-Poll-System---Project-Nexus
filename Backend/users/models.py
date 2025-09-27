from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    """
    Custom user model extending Django's AbstractUser.
    
    This model adds additional fields to the default user model, 
    allowing for more flexible user management. Currently, it includes:

    Attributes:
        phone_number (CharField): Optional phone number of the user. 
            Maximum length of 15 characters. Can be blank or null.
    
    Inherits:
        username, email, first_name, last_name, is_staff, is_active, date_joined, etc.
        from AbstractUser.
    """

    phone_number = models.CharField(
        max_length=15,
        blank=True,
        null=True,
        help_text="Optional contact phone number of the user"
    )

    def __str__(self):
        """
        String representation of the user.

        Returns:
            str: The username of the user.
        """
        return self.username
