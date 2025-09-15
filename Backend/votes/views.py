from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Vote
from polls.models import Poll, Option
from .serializers import VoteSerializer

# POST vote
@api_view(["POST"])
def cast_vote(request, poll_id):
    try:
        poll = Poll.objects.get(id=poll_id)
    except Poll.DoesNotExist:
        return Response({"error": "Poll not found"}, status=status.HTTP_404_NOT_FOUND)

    option_id = request.data.get("option_id")
    try:
        option = Option.objects.get(id=option_id, poll=poll)
    except Option.DoesNotExist:
        return Response({"error": "Invalid option"}, status=status.HTTP_400_BAD_REQUEST)

    # Prevent duplicate vote (basic check – extend with user auth if needed)
    existing_vote = Vote.objects.filter(poll=poll, option=option, voter=request.META.get("REMOTE_ADDR")).first()
    if existing_vote:
        return Response({"error": "Duplicate vote detected"}, status=status.HTTP_400_BAD_REQUEST)

    vote = Vote.objects.create(poll=poll, option=option, voter=request.META.get("REMOTE_ADDR"))
    return Response({"message": "Vote cast successfully"}, status=status.HTTP_201_CREATED)

# GET all votes (admin/debug)
@api_view(["GET"])
def vote_list(request, poll_id):
    votes = Vote.objects.filter(poll_id=poll_id)
    serializer = VoteSerializer(votes, many=True)
    return Response(serializer.data)
