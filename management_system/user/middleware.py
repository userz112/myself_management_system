from django.http import JsonResponse
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError,InvalidToken
from .models import User

class JWTMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response


    def __call__(self, request):
        whitelist = [
            '/user/login/',
        ]
        if request.path.startswith('/media/') or request.path.startswith('/static/'):
            return self.get_response(request)
        if request.path not in whitelist:
            token = request.META.get('HTTP_AUTHORIZATION')
            if not token:
                return self.get_response(request)
            if token.startswith('Bearer '):
                token = token[7:]
            try:
                refresh = RefreshToken(token)
                user_id = refresh['user_id']
                request.user = User.objects.get(id=user_id)
            except (TokenError,InvalidToken):
                return JsonResponse({'msg': 'token is invalid','code':'401'},status=401)
            except User.DoesNotExist:
                return JsonResponse({'msg': 'user not found', 'code': '401'}, status=401)
        else:
            return self.get_response(request)
        return self.get_response(request)



