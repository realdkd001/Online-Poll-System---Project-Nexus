from rest_framework import serializers
from .models import Vote


class VoteSerializer(serializers.ModelSerializer):
    """
    Serializer for Vote model.

    Represents a single vote cast in a poll, including the voter, the poll, 
    the selected option, and the timestamp when the vote was created.
    """

    class Meta:
        model = Vote
        fields = ["id", "poll", "option", "voter", "created_at"]
        read_only_fields = ["id", "voter", "created_at"]  # These are auto-generated


class CastVoteSerializer(serializers.Serializer):
    """
    Serializer for casting a vote.

    Used to validate incoming request data when a user casts a vote.
    Contains only the option ID that the user wants to vote for.
    """

    option_id = serializers.IntegerField(
        help_text="ID of the option being voted for",
        required=True
    )
