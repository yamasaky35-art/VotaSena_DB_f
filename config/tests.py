import json
from types import SimpleNamespace

from django.test import SimpleTestCase
from rest_framework import status
from rest_framework.exceptions import NotFound, ValidationError
from rest_framework.response import Response

from config.responses import APIJSONRenderer, APIResponse, api_exception_handler


class APIResponseTests(SimpleTestCase):
    def test_json_renderer_wraps_created_resources(self):
        response = Response({"id": 7}, status=status.HTTP_201_CREATED)
        rendered = APIJSONRenderer().render(
            response.data,
            renderer_context={
                "request": SimpleNamespace(method="POST"),
                "response": response,
            },
        )

        self.assertEqual(
            json.loads(rendered),
            {
                "status_code": status.HTTP_201_CREATED,
                "exception": None,
                "message": "Se creó satisfactoriamente.",
                "response": {"id": 7},
            },
        )

    def test_delete_response_includes_message_and_uses_body_compatible_status(self):
        response = Response(status=status.HTTP_204_NO_CONTENT)
        rendered = APIJSONRenderer().render(
            response.data,
            renderer_context={
                "request": SimpleNamespace(method="DELETE"),
                "response": response,
            },
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(
            json.loads(rendered),
            {
                "status_code": status.HTTP_200_OK,
                "exception": None,
                "message": "Se eliminó satisfactoriamente.",
                "response": None,
            },
        )

    def test_api_response_uses_standard_envelope(self):
        response = APIResponse(
            status_code=status.HTTP_201_CREATED,
            message="Recurso creado.",
            response={"id": 7},
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(
            response.data,
            {
                "status_code": status.HTTP_201_CREATED,
                "exception": None,
                "message": "Recurso creado.",
                "response": {"id": 7},
            },
        )

    def test_validation_errors_include_details_and_standard_message(self):
        errors = {"nombre": ["Este campo es obligatorio."]}

        response = api_exception_handler(ValidationError(errors), {})

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data["exception"], "ValidationError")
        self.assertEqual(response.data["message"], "La solicitud contiene datos inválidos.")
        self.assertEqual(response.data["response"], errors)

    def test_handled_api_exceptions_preserve_status_and_message(self):
        response = api_exception_handler(NotFound("No encontrado."), {})

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(response.data["exception"], "NotFound")
        self.assertEqual(response.data["message"], "No encontrado.")
        self.assertEqual(response.data["response"], {"detail": "No encontrado."})

    def test_unhandled_exceptions_return_generic_server_error(self):
        error = RuntimeError("internal detail")

        with self.assertLogs("config.responses", level="ERROR"):
            response = api_exception_handler(error, {})

        self.assertEqual(
            response.status_code,
            status.HTTP_500_INTERNAL_SERVER_ERROR,
        )
        self.assertEqual(response.data["exception"], "RuntimeError")
        self.assertEqual(
            response.data["message"],
            "Se produjo un error interno del servidor.",
        )
        self.assertIsNone(response.data["response"])
        self.assertNotIn("internal detail", str(response.data))
