from rest_framework import viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Project, DashboardStat, ContactMessage
from .serializers import ProjectSerializer, StatSerializer, ContactSerializer


@api_view(['GET'])
def api_root(request):
    """Root API endpoint with available resources"""
    return Response({
        'message': 'Madhavareddy Portfolio API',
        'version': '1.0.0',
        'endpoints': {
            'projects': request.build_absolute_uri('/api/projects/'),
            'stats': request.build_absolute_uri('/api/stats/'),
            'admin': request.build_absolute_uri('/admin/'),
        }
    })

@api_view(['POST'])
def save_contact_message(request):
    """
    API endpoint to save contact form submissions to the database.
    """
    serializer = ContactSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"status": "success", "message": "Saved to DB"}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.all().order_by('-id')
    serializer_class = ProjectSerializer

class DashboardStatViewSet(viewsets.ModelViewSet):
    queryset = DashboardStat.objects.all()
    serializer_class = StatSerializer

class StatViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = DashboardStat.objects.all()
    serializer_class = StatSerializer

class ContactViewSet(viewsets.ModelViewSet):
    queryset = ContactMessage.objects.all().order_by('-id')
    serializer_class = ContactSerializer