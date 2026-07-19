from config.redis_client import redis_client
from apps.organizations.services import PlanService


class RateLimiter:

    WINDOW = 60

    @classmethod
    def allow_request(cls, api_key):

        # Get rate limit from PlanService (Redis -> DB)
        limit = PlanService.get_rate_limit(
            api_key.project.organization
        )

        redis_key = f"rate_limit:{api_key.prefix}"

        current_requests = redis_client.get(redis_key)

        # First request
        if current_requests is None:

            redis_client.set(
                redis_key,
                1,
                ex=cls.WINDOW
            )

            return {
                "allowed": True,
                "remaining": limit - 1,
                "retry_after": None,
            }

        # Limit exceeded
        if int(current_requests) >= limit:

            return {
                "allowed": False,
                "remaining": 0,
                "retry_after": redis_client.ttl(redis_key),
            }

        # Increase request count
        redis_client.incr(redis_key)

        return {
            "allowed": True,
            "remaining": limit - int(current_requests) - 1,
            "retry_after": None,
        }