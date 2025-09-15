from django.db import models
from polls.models import Poll, Option

class Vote(models.Model):
    poll = models.ForeignKey(Poll, related_name="votes", on_delete=models.CASCADE)
    option = models.ForeignKey(Option, related_name="votes", on_delete=models.CASCADE)
    voter = models.CharField(max_length=255)  # store IP or user_id if you add auth
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Vote for {self.option.text} in {self.poll.title}"
