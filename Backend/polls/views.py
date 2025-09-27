from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from .models import Poll
from .serializers import PollSerializer


class PollListView(APIView):
    """
    API view to list all polls.
    """

    @swagger_auto_schema(
        operation_summary="List all polls",
        operation_description=(
            "Retrieve a list of all polls with their details, including ID, title, "
            "created date, and expiry date (if set)."
        ),
        responses={200: PollSerializer(many=True)}
    )
    def get(self, request):
        """
        GET /polls/

        Returns a list of all polls.

        Example Response:
        [
            {
                "id": 1,
                "title": "Favorite Programming Language",
                "created_at": "2025-09-26T10:00:00Z",
                "expiry_date": "2025-10-01T10:00:00Z"
            },
            ...
        ]
        """
        polls = Poll.objects.all()
        serializer = PollSerializer(polls, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class PollCreateView(APIView):
    """
    API view to create a new poll.
    """

    @swagger_auto_schema(
        operation_summary="Create a new poll",
        operation_description=(
            "Create a new poll by providing a title and optional expiry date. "
            "Returns the created poll details."
        ),
        request_body=PollSerializer,
        responses={201: PollSerializer, 400: "Validation errors"}
    )
    def post(self, request):
        """
        POST /polls/create/

        Request body should contain:
        {
            "title": "Poll Title",
            "expiry_date": "YYYY-MM-DDTHH:MM:SSZ" (optional)
        }

        Returns the created poll on success.
        """
        serializer = PollSerializer(data=request.data)
        if serializer.is_valid():
            poll = serializer.save()
            return Response(PollSerializer(poll).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PollDetailView(APIView):
    """
    API view to retrieve or delete a specific poll by ID.
    """

    @swagger_auto_schema(
        operation_summary="Get poll details",
        operation_description="Retrieve detailed information about a specific poll using its ID.",
        manual_parameters=[
            openapi.Parameter(
                "poll_id",
                openapi.IN_PATH,
                description="ID of the poll to retrieve",
                type=openapi.TYPE_INTEGER,
                required=True
            )
        ],
        responses={200: PollSerializer, 404: "Poll not found"}
    )
    def get(self, request, poll_id):
        """
        GET /polls/{poll_id}/

        Returns detailed information of a specific poll.

        Example Response:
        {
            "id": 1,
            "title": "Favorite Programming Language",
            "created_at": "2025-09-26T10:00:00Z",
            "expiry_date": "2025-10-01T10:00:00Z"
        }
        """
        try:
            poll = Poll.objects.get(id=poll_id)
        except Poll.DoesNotExist:
            return Response({"error": "Poll not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = PollSerializer(poll)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @swagger_auto_schema(
        operation_summary="Delete a poll",
        operation_description=(
            "Delete a poll permanently by providing its ID. "
            "This action cannot be undone."
        ),
        manual_parameters=[
            openapi.Parameter(
                "poll_id",
                openapi.IN_PATH,
                description="ID of the poll to delete",
                type=openapi.TYPE_INTEGER,
                required=True
            )
        ],
        responses={204: "Poll deleted successfully", 404: "Poll not found"}
    )
    def delete(self, request, poll_id):
        """
        DELETE /polls/{poll_id}/

        Deletes the specified poll. Returns no content on success.

        Example Response (Success):
        {
            "message": "Poll deleted successfully"
        }

        Example Response (Poll Not Found):
        {
            "error": "Poll not found"
        }
        """
        try:
            poll = Poll.objects.get(id=poll_id)
            poll.delete()
            return Response({"message": "Poll deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        except Poll.DoesNotExist:
            return Response({"error": "Poll not found"}, status=status.HTTP_404_NOT_FOUND)
