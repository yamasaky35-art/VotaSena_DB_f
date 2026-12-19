import logging
from typing import Any

from rest_framework import status
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from rest_framework.renderers import JSONRenderer

logger = logging.getLogger(__name__)

_SUCCESS_MESSAGES = {
    "GET": "Consulta realizada satisfactoriamente.",
    "POST": "Se creó satisfactoriamente.",
    "PUT": "Se actualizó satisfactoriamente.",
    "PATCH": "Se actualizó satisfactoriamente.",
    "DELETE": "Se eliminó satisfactoriamente.",
}


class APIResponse(Response):
    """Standard response envelope shared by the API services."""

    def __init__(
        self,
        *,
        status_code: int,
        message: str,
        response: Any = None,
        exception: str | None = None,
        headers: dict[str, str] | None = None,
    ) -> None:
        super().__init__(
            data={
                "status_code": status_code,
                "exception": exception,
                "message": message,
                "response": response,
            },
            status=status_code,
            headers=headers,
        )


class APIJSONRenderer(JSONRenderer):
    """Wrap successful JSON responses in the shared API response envelope."""

    def render(
        self,
        data: Any,
        accepted_media_type: str | None = None,
        renderer_context: dict[str, Any] | None = None,
    ) -> bytes:
        context = renderer_context or {}
        response = context.get("response")

        if response is not None and response.status_code < status.HTTP_400_BAD_REQUEST:
            if response.status_code == status.HTTP_204_NO_CONTENT:
                response.status_code = status.HTTP_200_OK

            if not (
                isinstance(data, dict)
                and {"status_code", "exception", "message", "response"}.issubset(data)
            ):
                request = context.get("request")
                method = getattr(request, "method", "")
                data = {
                    "status_code": response.status_code,
                    "exception": None,
                    "message": _SUCCESS_MESSAGES.get(
                        method,
                        "Solicitud procesada satisfactoriamente.",
                    ),
                    "response": data,
                }

        return super().render(data, accepted_media_type, renderer_context)


def api_exception_handler(exc: Exception, context: dict[str, Any]) -> Response:
    """Return all DRF service errors using the shared response envelope."""
    from rest_framework.views import exception_handler

    drf_response = exception_handler(exc, context)

    if drf_response is None:
        logger.error(
            "Unhandled API exception",
            exc_info=(type(exc), exc, exc.__traceback__),
        )
        return APIResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            exception=type(exc).__name__,
            message="Se produjo un error interno del servidor.",
        )

    if isinstance(exc, ValidationError):
        message = "La solicitud contiene datos inválidos."
    else:
        detail = drf_response.data
        if isinstance(detail, dict):
            detail = detail.get("detail")
        message = str(detail) if detail is not None else "La solicitud no pudo procesarse."

    return APIResponse(
        status_code=drf_response.status_code,
        exception=type(exc).__name__,
        message=message,
        response=drf_response.data,
        headers=drf_response.headers,
    )
