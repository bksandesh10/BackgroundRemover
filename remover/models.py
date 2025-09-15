from django.db import models


class Photo(models.Model):
    original = models.ImageField(upload_to='originals/')
    output = models.ImageField(upload_to='output/' , null=True , blank=True)
    upload_date = models.DateTimeField(auto_now_add=True)