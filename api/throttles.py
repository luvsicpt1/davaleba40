from rest_framework.throttling import SimpleRateThrottle


class PostMethodRateThrottle(SimpleRateThrottle):
    scope = 'post_method'
    rate = '1/10s'

    def get_cache_key(self, request, view):
        if request.method != 'POST':
            return None

        ident = self.get_ident(request)

        return self.cache_format % {
            'scope': self.scope,
            'ident': ident
        }