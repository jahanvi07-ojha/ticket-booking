from api.errors import BadRequest


def body_field(request, name):
    """Read one field from a JSON object body."""
    if not isinstance(request.data, dict):
        raise BadRequest("The request body must be a JSON object.")
    return request.data.get(name)
