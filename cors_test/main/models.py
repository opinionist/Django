from django.db import models
from django.utils.translation import gettext_lazy as _
from django.conf import settings

class MainModel(models.Model):
    main = models.CharField(_("메인"), max_length=50)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, verbose_name=_("사용자"), on_delete=models.CASCADE)
    
    def __str__(self) -> str:
        return f"{self.user}의 메인 DB"