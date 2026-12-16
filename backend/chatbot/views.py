from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .gemini import generate_response
import requests

class ChatView(APIView):
    def get_products(self):
        url="http://127.0.0.1:8000/api/products"
        response=requests.get(url)
        products=response.json()
        return products
    
    def post(self, request):
        user_message=request.data.get("message")
        if not user_message:
            return Response({"error": "message is required"},status=status.HTTP_400_BAD_REQUEST)
        try:
            products= self.get_products()
            answer=generate_response(user_message,products)
        except Exception as e:
            print(e)
            return Response(
                {"error":"something went wrong"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
        return Response({"reply":answer},status=status.HTTP_200_OK)

