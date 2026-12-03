from rest_framework import serializers


class ChatRequestSerializer(serializers.Serializer):
    message = serializers.CharField(
        max_length=2000,
        allow_blank=False,
        trim_whitespace=True,
    )


class ToolResultSerializer(serializers.Serializer):
    tool = serializers.CharField()
    data = serializers.JSONField()


class ChatResponseSerializer(serializers.Serializer):
    reply = serializers.CharField()
    tool_results = ToolResultSerializer(many=True)