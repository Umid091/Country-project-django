from django.contrib import admin

from users.models import Users,EmailCode

admin.site.register([Users,EmailCode])
