from rest_framework.decorators import api_view
from rest_framework.response import Response
from core.services.auth_service import AuthService

@api_view(['POST'])
def login_view(request):
    data = request.data
    service = AuthService()
    result = service.login(data.get('username'), data.get('password'))
    return Response(result)
