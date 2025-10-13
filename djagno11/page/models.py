from django.db import models
from django.utils.translation import gettext_lazy as _
from django.conf import settings
# Create your models here.

class BoardModel(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, verbose_name=_("유저"), on_delete=models.CASCADE)
    content = models.CharField(_("보드"), max_length=50)
    
    def __str__(self):
        return str(self.user)

class CommnetModel(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, verbose_name=_("유저"), on_delete=models.CASCADE)
    content = models.CharField(_("내용"), max_length=50)
    board = models.ForeignKey(BoardModel, verbose_name=_("댓글"), on_delete=models.CASCADE)
    
    def __str__(self):
        return str(self.user)
