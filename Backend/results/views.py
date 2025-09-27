from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from polls.models import Poll, Option
from votes.models import Vote


@swagger_auto_schema(
    method="get",
    operation_summary="Get poll results",
    operation_description=(
        "Retrieve the results of a specific poll, including all available options "
        "and the number of votes each option has received. "
        "This endpoint provides a summary of the poll's current voting status."
    ),
    manual_parameters=[
        openapi.Parameter(
            "poll_id",
            openapi.IN_PATH,
            description="ID of the poll to fetch results for",
            type=openapi.TYPE_INTEGER,
            required=True
        )
    ],
    responses={
        200: openapi.Response(
            description="Poll results retrieved successfully",
            examples={
                "application/json": {
                    "id": 1,
                    "title": "Favorite Programming Language",
                    "created_at": "2025-09-26T10:00:00Z",
                    "expiry_date": "2025-10-01T10:00:00Z",
                    "results": [
                        {"option": "Python", "votes": 42},
                        {"option": "JavaScript", "votes": 27}
                    ]
                }
            }
        ),
        404: "Poll not found"
    }
)
@api_view(["GET"])
def poll_results(request, poll_id):
    """
    Retrieve Poll Results
    
    Args:
        request (Request): HTTP request object.
        poll_id (int): ID of the poll for which to fetch results.

    Returns:
        Response: JSON response containing poll details and vote counts per option, 
                  or an error message if the poll does not exist.
    
    Example Response (Success):
    {
        "id": 1,
        "title": "Favorite Programming Language",
        "created_at": "2025-09-26T10:00:00Z",
        "expiry_date": "2025-10-01T10:00:00Z",
        "results": [
            {"option": "Python", "votes": 42},
            {"option": "JavaScript", "votes": 27}
        ]
    }
    
    Example Response (Poll Not Found):
    {
        "error": "Poll not found"
    }
    """
    try:
        poll = Poll.objects.get(id=poll_id)
    except Poll.DoesNotExist:
        return Response({"error": "Poll not found"}, status=status.HTTP_404_NOT_FOUND)

    results = []
    options = Option.objects.filter(poll=poll)
    for option in options:
        vote_count = Vote.objects.filter(poll=poll, option=option).count()
        results.append({
            "option": option.text,
            "votes": vote_count,
        })

    return Response({
        "id": poll.id,
        "title": poll.title,
        "created_at": poll.created_at,
        "expiry_date": poll.expiry_date,
        "results": results,
    }, status=status.HTTP_200_OK)
