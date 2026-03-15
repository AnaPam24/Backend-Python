from rest_framework.views import exception_handler


def custom_exception_handler(exc, context):
    handlers = {
        'ValidationError': _handle_validation_error,
        'Http404': _handle_not_found_error,
        'PermissionDenied': _handle_generic_error,
        'NotAuthenticated': _handle_authentication_error
    }

    response = exception_handler(exc, context)

    if response is not None:
        response.data['status_code'] = response.status_code

    exception_class = exc.__class__.__name__

    if exception_class in handlers:
        return handlers[exception_class](exc, context, response)
    return response


def _handle_validation_error(exc, context, response):
    init_response_data = response.data
    del init_response_data['status_code']
    response.data = {
        'status': False,
        'code': response.status_code,
        'message': response.reason_phrase,
        'error_type': exc.__class__.__name__,
        'errors': init_response_data,
        'data': []
    }
    return response


def _handle_authentication_error(exc, context, response):
    init_response_data = response.data
    del init_response_data['status_code']
    response.data = {
        'status': False,
        'code': response.status_code,
        'message': response.reason_phrase,
        'error_type': exc.__class__.__name__,
        'errors': init_response_data,
        'data': []
    }
    return response


def _handle_not_found_error(exc, context, response):
    init_response_data = response.data
    del init_response_data['status_code']
    response.data = {
        'status': False,
        'code': response.status_code,
        'message': response.reason_phrase,
        'error_type': exc.__class__.__name__,
        'errors': init_response_data,
        'data': []
    }
    return response


def _handle_generic_error(exc, context, response):
    init_response_data = response.data
    del init_response_data['status_code']
    response.data = {
        'status': False,
        'code': response.status_code,
        'message': response.reason_phrase,
        'error_type': exc.__class__.__name__,
        'errors': init_response_data,
        'data': []
    }
    return response
