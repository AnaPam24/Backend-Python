from ..models import UserProfile


class UserAddExtraInfoMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        return self.get_response(request)

    def process_request(self, request):
        if request.user.is_authenticated():
            request.user['profiles'] = ['prueba1', 'prueba2']

