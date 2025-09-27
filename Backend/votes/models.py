from django.db import models
from polls.models import Poll, Option
from django.conf import settings


class Vote(models.Model):
    """
    Model representing a vote cast by a user in a poll.

    Attributes:
        poll (ForeignKey): The poll this vote belongs to.
        option (ForeignKey): The option selected by the voter.
        voter (ForeignKey): The user who cast the vote.
        created_at (DateTimeField): Timestamp when the vote was created.
    """

    poll = models.ForeignKey(
        Poll,
        on_delete=models.CASCADE,
        related_name="votes",
        help_text="The poll that this vote belongs to"
    )
    option = models.ForeignKey(
        Option,
        on_delete=models.CASCADE,
        related_name="votes",
        help_text="The option selected by the voter"
    )
    voter = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        help_text="The user who cast the vote"
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text="Timestamp when the vote was created"
    )

    class Meta:
        verbose_name = "Vote"
        verbose_name_plural = "Votes"
        unique_together = ("poll", "voter")  # Prevent duplicate votes by the same user
        ordering = ["-created_at"]  # Latest votes first

    def __str__(self):
        """
        String representation of a vote.

        Returns:
            str: Describes the voter, poll, and selected option.
        """
        return f"Vote by {self.voter} for '{self.option.text}' in poll '{self.poll.title}'"
