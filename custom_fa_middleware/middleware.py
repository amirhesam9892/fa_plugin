from django.utils import translation

class ForceFALanguageMiddleware:
    """
    Middleware to force 'fa-ir' language for all users.
    """
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        translation.activate('fa-ir')
        request.LANGUAGE_CODE = 'fa-ir'
        response = self.get_response(request)
        response['Content-Language'] = 'fa-ir'
        return response