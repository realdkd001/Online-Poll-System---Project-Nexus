from rest_framework.decorators import api_view
from rest_framework.response import Response
from polls.models import Poll, Option
from votes.models import Vote
from .serializers import ResultSerializer

@api_view(["GET"])
def poll_results(request, poll_id):
    try:
        poll = Poll.objects.get(id=poll_id)
    except Poll.DoesNotExist:
        return Response({"error": "Poll not found"}, status=404)

    options = Option.objects.filter(poll=poll)
    results = []
    for option in options:
        vote_count = Vote.objects.filter(option=option).count()
        results.append({"option": option.text, "votes": vote_count})

    serializer = ResultSerializer(results, many=True)
    return Response({
        "poll_id": poll.id,
        "title": poll.title,
        "results": serializer.data
    })
