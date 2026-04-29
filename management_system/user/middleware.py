import middleware
from django.http import JsonResponse
from rest_framework_simplejwt.tokens import AccessToken
from rest_framework_simplejwt.exceptions import TokenError, InvalidToken


class JWTMiddleware(middleware.Middleware):
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request):
        response = self.get_response(request)
        return response
    

    def process_request(self, request):
        whitelist = [
            '/user/login/',
        ]
        if request.path in whitelist:
            token = request.META.get('HTTP_AUTHORIZATION')
            if token and token.startswith('Bearer '):
                token = token[7:]
                
            else:
                return JsonResponse({'error': 'token is required'}, status=401)

                


        return None



