from django.db import models

class Ads(models.Model):
    title = models.CharField(max_length=200, blank=True, null=True)
    position = models.IntegerField()
    ads_code = models.TextField()

    def __str__(self):
        return self.title or "Ad Content"
