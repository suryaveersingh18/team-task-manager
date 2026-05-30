from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import User
from .serializers import (
    RegisterSerializer,
    UserProfileSerializer
)

class RegisterView(generics.CreateAPIView):

    queryset = User.objects.all()

    serializer_class = RegisterSerializer

class ProfileView(generics.GenericAPIView):

    permission_classes = [IsAuthenticated]

    serializer_class = UserProfileSerializer

    def get(self, request):

        serializer = self.get_serializer(
            request.user
        )

        return Response(serializer.data)