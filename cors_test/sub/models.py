from django.db import models
from main.models import MainModel
from django.conf import settings
from django.utils.translation import gettext_lazy as _

class SubModel(models.Model):
    main = models.ForeignKey(MainModel, verbose_name=_("매인"), on_delete=models.CASCADE)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, verbose_name=_(""), on_delete=models.CASCADE)
    sub = models.CharField(_("sub"), max_length=50)
    
    def __str__(self) -> str:
        return f"{self.user}의 {self.main}의 서브"