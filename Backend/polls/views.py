from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Poll, Option
from .serializers import PollSerializer, OptionSerializer

# GET all polls
@api_view(["GET"])
def poll_list(request):
    polls = Poll.objects.all()
    serializer = PollSerializer(polls, many=True)
    return Response(serializer.data)

# POST create poll
@api_view(["POST"])
def poll_create(request):
    serializer = PollSerializer(data=request.data)
    if serializer.is_valid():
        poll = serializer.save()
        return Response(PollSerializer(poll).data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# GET single poll
@api_view(["GET"])
def poll_detail(request, poll_id):
    try:
        poll = Poll.objects.get(id=poll_id)
    except Poll.DoesNotExist:
        return Response({"error": "Poll not found"}, status=status.HTTP_404_NOT_FOUND)
    serializer = PollSerializer(poll)
    return Response(serializer.data)

# DELETE poll (admin-only placeholder)
@api_view(["DELETE"])
def poll_delete(request, poll_id):
    try:
        poll = Poll.objects.get(id=poll_id)
        poll.delete()
        return Response({"message": "Poll deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    except Poll.DoesNotExist:
        return Response({"error": "Poll not found"}, status=status.HTTP_404_NOT_FOUND)
