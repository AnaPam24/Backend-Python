from django.http import JsonResponse
from rest_framework.response import Response
from rest_framework import status as rest_status


class CustomResponse(Response):

    def __init__(self,
                 status_code=rest_status.HTTP_200_OK,
                 status=True,
                 message='Success',
                 error_type=None,
                 errors=None,
                 data=None):
        super().__init__(data, status_code)

        if data is None:
            data = []
        if errors is None:
            errors = []

        self._status = status
        self._code = status_code
        self._message = message
        self._error_type = error_type
        self._data = data
        self._errors = errors

        self._response_data = {
            'status': self._status,
            'code': self._code,
            'message': self._message,
            'error_type': self._error_type,
            'errors': self._errors,
            'data': self._data
        }

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, status):
        self._status = status

    @property
    def code(self):
        return self._code

    @code.setter
    def code(self, code):
        self._code = code

    @property
    def message(self):
        return self._message

    @message.setter
    def message(self, message):
        self._message = message

    @property
    def error_type(self):
        return self._error_type

    @error_type.setter
    def error_type(self, error_type):
        self._error_type = error_type

    @property
    def data(self):
        return self._data

    @data.setter
    def data(self, data):
        self._data = data

    @property
    def errors(self):
        return self._errors

    @errors.setter
    def errors(self, errors):
        self._errors = errors

    @property
    def response_data(self):
        return self._response_data

    @response_data.setter
    def response_data(self, response_data):
        self._response_data = response_data

    def json(self):
        return JsonResponse(self.response_data)

