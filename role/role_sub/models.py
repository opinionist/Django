from django.db import models
from django.utils.translation import gettext_lazy as _
from django.conf import settings
from role_main.models import RoleMain

class RoleSub(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, verbose_name=_("사용자"), on_delete=models.CASCADE)
    main = models.ForeignKey(RoleMain, verbose_name=_(""), on_delete=models.CASCADE)
    sub = models.CharField(max_length=50)
    
    def __str__(self) -> str:
        return f"{self.user}의 서브"