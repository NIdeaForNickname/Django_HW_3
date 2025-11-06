import time

from django.http import HttpResponse


class TimeMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        self.users = {}

    def __call__(self, request):

        if request.path.contains('restricted-area'):
            ip = request.META.get('REMOTE_ADDR', '')

            user = self.users.get(ip, [])

            if len(user) > 4:
                if user[0] > time.time()+60:
                    return HttpResponse("Too many requests")
                user.append(time.time())
                user.pop(0)
                self.users[ip] = user
            else:
                user.append(time.time())
                self.users[ip] = user

        return self.get_response(request)
        