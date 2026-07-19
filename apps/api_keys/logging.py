from .models import UsageLog


def log_api_usage(request, response):


    api_key = getattr(request, "api_key", None)

    if api_key is None:
        return

    UsageLog.objects.create(
        api_key=api_key,
        endpoint=request.path,
        method=request.method,
        status_code=response.status_code,
    )