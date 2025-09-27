from rest_framework import serializers
from .models import Poll, Option


class OptionSerializer(serializers.ModelSerializer):
    """
    Serializer for poll options.

    Represents an option associated with a poll.
    """

    class Meta:
        model = Option
        fields = ["id", "text"]
        read_only_fields = ["id"]  # ID is auto-generated


class PollSerializer(serializers.ModelSerializer):
    """
    Serializer for polls.

    Handles serialization and deserialization of Poll instances,
    including nested options. Supports creation of a poll with its
    options in a single request.

    Attributes:
        options (OptionSerializer): Nested list of options for the poll.
    """

    options = OptionSerializer(many=True, required=False)

    class Meta:
        model = Poll
        fields = ["id", "title", "created_at", "expiry_date", "options"]
        read_only_fields = ["id", "created_at"]  
        
    def create(self, validated_data):
        """
        Create a Poll instance along with its nested options.

        Args:
            validated_data (dict): Validated data from the request, including optional options.

        Returns:
            Poll: The newly created Poll instance with associated options.

        Example Request Data:
        {
            "title": "Favorite Programming Language",
            "expiry_date": "2025-10-01T10:00:00Z",
            "options": [
                {"text": "Python"},
                {"text": "JavaScript"}
            ]
        }

        Notes:
            - If 'options' are not provided, an empty list is used.
            - Each option is automatically linked to the created poll.
        """
        options_data = validated_data.pop("options", [])
        poll = Poll.objects.create(**validated_data)
        for option in options_data:
            Option.objects.create(poll=poll, **option)
        return poll
