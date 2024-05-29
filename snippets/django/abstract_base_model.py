from django.db import models

class AbstractBaseModel(models.Model):
  created_at = models.DateTimeField(auto_now_add=True)
  created_user
  updated_at = models.DateTimeField(auto_now=True)
  updated_user
  is_active = models.BooleanField(default=True)
  is_deleted = models.BooleanField(default=False)
  deleted_at
  deleted_user

  class Meta:
    abstract = True
