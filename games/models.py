from django.db import models

class Game(models.Model):
    title = models.CharField(max_length=30)
    genre = models.CharField(max_length=30)
    size = models.FloatField()
    completion = models.BooleanField(default=False)
    steam_link = models.URLField()
    rating = models.FloatField()
    hours_played = models.IntegerField()
    notes = models.TextField(blank=True)
    cover_url = models.URLField(blank=True)
    background_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.title

