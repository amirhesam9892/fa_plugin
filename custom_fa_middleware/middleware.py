class ForceFALanguageMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        from django.utils import translation
        translation.activate('fa-ir')
        request.LANGUAGE_CODE = 'fa-ir'
        response = self.get_response(request)
        response['Content-Language'] = 'fa-ir'
        
        # اضافه کردن کوکی برای MFEها
        response.set_cookie(
            'openedx-language-preference', 'fa-ir', 
            max_age=31536000,  # یک سال
            path='/'
        )
        return response
