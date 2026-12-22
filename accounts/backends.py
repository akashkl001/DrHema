from django.contrib.auth.backends import ModelBackend
from django.contrib.auth.models import User
class EmailOrUsername(ModelBackend):
    def authenticate(self, request, username=None, password=None, **kw):
        if username and '@' in username:
            u = User.objects.filter(email__iexact=username).first()
            username = u.username if u else username
        return super().authenticate(request, username=username, password=password, **kw)
