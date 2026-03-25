from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.throttling import ScopedRateThrottle
from rest_framework import status

class PostListView(APIView):
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = 'posts_list'

    def get(self, request):
        return Response({"message": "პოსტების სია წარმატებით ჩაიტვირთა."}, status=status.HTTP_200_OK)

class PostCreateView(APIView):
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = 'posts_create'

    def post(self, request):
        return Response({"message": "პოსტი წარმატებით შეიქმნა."}, status=status.HTTP_201_CREATED)
