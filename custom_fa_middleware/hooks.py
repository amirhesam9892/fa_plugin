def register():
    from tutor.middleware import LMS_MIDDLEWARE_CLASSES
    LMS_MIDDLEWARE_CLASSES.append(
        'custom_fa_middleware.middleware.ForceFALanguageMiddleware'
    )