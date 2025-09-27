from django.db import models


class Poll(models.Model):
    """
    Model representing a poll.

    Attributes:
        title (CharField): The title or question of the poll.
        created_at (DateTimeField): Timestamp when the poll was created (auto-generated).
        expiry_date (DateTimeField): Optional date and time when the poll expires.
    """

    title = models.CharField(max_length=255, help_text="Title or question of the poll")
    created_at = models.DateTimeField(auto_now_add=True, help_text="Poll creation timestamp")
    expiry_date = models.DateTimeField(
        null=True,
        blank=True,
        help_text="Optional expiration date/time for the poll"
    )

    class Meta:
        verbose_name = "Poll"
        verbose_name_plural = "Polls"
        ordering = ["-created_at"]  # Latest polls first

    def __str__(self):
        """
        String representation of the poll.
        
        Returns:
            str: The title of the poll.
        """
        return self.title


class Option(models.Model):
    """
    Model representing an option for a poll.

    Attributes:
        poll (ForeignKey): Reference to the poll this option belongs to.
        text (CharField): Text description of the option.
    """

    poll = models.ForeignKey(
        Poll,
        related_name="options",
        on_delete=models.CASCADE,
        help_text="The poll this option belongs to"
    )
    text = models.CharField(max_length=255, help_text="Text of the poll option")

    class Meta:
        verbose_name = "Option"
        verbose_name_plural = "Options"
        unique_together = ("poll", "text")  # Ensures option text is unique within a poll

    def __str__(self):
        """
        String representation of the option.
        
        Returns:
            str: The option text followed by the poll title.
        """
        return f"{self.text} ({self.poll.title})"
