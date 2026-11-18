from django.db import models

class SitesSetting(models.Model):
    banner=models.ImageField(upload_to='media/site/')
    caption=models.TextField()
