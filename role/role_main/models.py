from django.db import models
from django.utils.translation import gettext_lazy as _
# Create your models here.
from django.conf import settings
class RoleMain(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, verbose_name=_("사용자"), on_delete=models.CASCADE)
    main = models.CharField(_(""), max_length=50)
    
    def __str__(self) -> str:
        return f"{self.user}의 메인"