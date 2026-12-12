
import threading

# Application-wide request counter
global_requests = 0

# Prevent simultaneous requests from exceeding the limit
quota_lock = threading.Lock()


def consume_request(session_requests):
    global global_requests

    SESSION_LIMIT = 5
    GLOBAL_LIMIT = 100

    with quota_lock:

        if session_requests >= SESSION_LIMIT:
            return False, session_requests, (
                "You have reached the limit of 5 AI requests "
                "for this session."
            )

        if global_requests >= GLOBAL_LIMIT:
            return False, session_requests, (
                "The application has reached its AI request "
                "limit. Please try again later."
            )

        global_requests += 1
        session_requests += 1

        return True, session_requests, "Request allowed."
