from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .gemini import generate_response

class ChatView(APIView):
    def post(self, request):
        user_message=request.data.get("message")
        if not user_message:
            return Response({"error": "message is required"},status=status.HTTP_400_BAD_REQUEST)
        answer=generate_response(user_message)
        return Response({"reply":answer})

