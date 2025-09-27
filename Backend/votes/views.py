from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from .serializers import CastVoteSerializer, VoteSerializer
from polls.models import Poll, Option
from .models import Vote


@swagger_auto_schema(
    method="post",
    operation_summary="Cast a vote",
    operation_description=(
        "Allows an authenticated user to cast a vote for a specific poll. "
        "Each user can vote only once per poll. "
        "The option must belong to the poll."
    ),
    request_body=CastVoteSerializer,
    responses={
        201: "Vote cast successfully",
        400: "Invalid request or user has already voted",
        404: "Poll or option not found"
    }
)
@api_view(["POST"])
@permission_classes([IsAuthenticated])
def cast_vote(request, poll_id):
    """
    Cast a vote for a poll.

    Args:
        request (Request): Authenticated request containing 'option_id'.
        poll_id (int): ID of the poll to vote in.

    Returns:
        Response: Success message if vote is cast, or error details.

    Example Request:
    {
        "option_id": 3
    }

    Example Response (Success):
    {
        "message": "Vote cast successfully"
    }

    Example Response (Error - Duplicate vote):
    {
        "error": "You have already voted"
    }

    Example Response (Error - Invalid option):
    {
        "error": "Invalid option"
    }
    """
    serializer = CastVoteSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    option_id = serializer.validated_data["option_id"]

    # Check if poll exists
    try:
        poll = Poll.objects.get(id=poll_id)
    except Poll.DoesNotExist:
        return Response({"error": "Poll not found"}, status=status.HTTP_404_NOT_FOUND)

    # Check if option belongs to the poll
    try:
        option = Option.objects.get(id=option_id, poll=poll)
    except Option.DoesNotExist:
        return Response({"error": "Invalid option"}, status=status.HTTP_400_BAD_REQUEST)

    # Prevent duplicate voting
    if Vote.objects.filter(poll=poll, voter=request.user).exists():
        return Response({"error": "You have already voted"}, status=status.HTTP_400_BAD_REQUEST)

    # Save vote
    Vote.objects.create(poll=poll, option=option, voter=request.user)
    return Response({"message": "Vote cast successfully"}, status=status.HTTP_201_CREATED)


@swagger_auto_schema(
    method="get",
    operation_summary="List votes for a poll",
    operation_description=(
        "Retrieve all votes for a specific poll. Intended for admin or debugging purposes. "
        "Returns each vote with the voter and selected option."
    ),
    responses={200: VoteSerializer(many=True), 404: "Poll not found"}
)
@api_view(["GET"])
def vote_list(request, poll_id):
    """
    List all votes for a specific poll.

    Args:
        request (Request): HTTP request object.
        poll_id (int): ID of the poll to fetch votes for.

    Returns:
        Response: List of votes for the poll.

    Example Response:
    [
        {
            "id": 1,
            "poll": 2,
            "option": 3,
            "voter": 5,
            "created_at": "2025-09-26T12:34:56Z"
        },
        ...
    ]
    """
    votes = Vote.objects.filter(poll_id=poll_id)
    serializer = VoteSerializer(votes, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)
