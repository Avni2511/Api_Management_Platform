from django.utils import timezone

from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed
from rest_framework.exceptions import Throttled

from .rate_limit import RateLimiter
from .services import authenticate_api_key


class APIKeyAuthentication(BaseAuthentication):

    def authenticate(self, request):


        raw_key = request.headers.get("X-API-Key")

       
        if not raw_key:
            return None

       
        api_key = authenticate_api_key(raw_key)

        if api_key is None:
            raise AuthenticationFailed("Invalid API Key")

      
        if not api_key.is_active:
            raise AuthenticationFailed("API Key is inactive.")

      
        if (
            api_key.expires_at is not None
            and api_key.expires_at <= timezone.now()
        ):
            raise AuthenticationFailed("API Key has expired.")

       
        api_key.last_used_at = timezone.now()
        api_key.save(update_fields=["last_used_at"])

      
        request.api_key = api_key

     
        rate_limit = RateLimiter.allow_request(api_key)

        if not rate_limit["allowed"]:
            raise Throttled(
                detail=(
                    f"Rate limit exceeded. "
                    f"Try again in {rate_limit['retry_after']} seconds."
                )
            )

        return (None, api_key)