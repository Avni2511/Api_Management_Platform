from rest_framework.views import APIView

from .logging import log_api_usage


class BaseAPIView(APIView):

    def finalize_response(self, request, response, *args, **kwargs):

        response = super().finalize_response(
            request,
            response,
            *args,
            **kwargs,
        )

        log_api_usage(request, response)

        return response