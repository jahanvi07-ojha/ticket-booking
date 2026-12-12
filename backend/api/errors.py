"""Domain errors; DRF turns each into a JSON response with its status code."""
from rest_framework.exceptions import APIException


class BadRequest(APIException):
    status_code = 400


class Unauthorized(APIException):
    status_code = 401


class Forbidden(APIException):
    status_code = 403


class NotFound(APIException):
    status_code = 404


class Conflict(APIException):
    status_code = 409
