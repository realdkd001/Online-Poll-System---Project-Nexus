from rest_framework import serializers

class ResultSerializer(serializers.Serializer):
    option = serializers.CharField()
    votes = serializers.IntegerField()
