from rest_framework.views import exception_handler
from rest_framework.exceptions import Throttled

def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)
    if isinstance(exc, Throttled):
        custom_response_data = {
            'error': 'Too Many Requests',
            'message': 'თქვენ გადააჭარბეთ მოთხოვნების დასაშვებ ლიმიტს. გთხოვთ, ცოტა ხანი დაისვენოთ.',
            'try_again_in_seconds': exc.wait
        }
        response.data = custom_response_data

    return response