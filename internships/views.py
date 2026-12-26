from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import InternshipRequest, StudentProfile
from .serializers import InternshipRequestSerializer


class InternshipRequestViewSet(viewsets.ModelViewSet):
    queryset = InternshipRequest.objects.all()
    serializer_class = InternshipRequestSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = InternshipRequest.objects.all()
        status_filter = self.request.query_params.get('status')

        if status_filter:
            queryset = queryset.filter(status=status_filter.upper())

        return queryset

    def perform_create(self, serializer):
        profile = StudentProfile.objects.get(user=self.request.user)
        serializer.save(student=profile)

    @action(detail=True, methods=['post'])
    def approve(self, request, pk=None):
        internship = self.get_object()
        internship.status = 'APPROVED'
        internship.save()

        return Response(
            self.get_serializer(internship).data,
            status=status.HTTP_200_OK
        )