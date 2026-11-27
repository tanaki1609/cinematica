from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator


class Director(models.Model):
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    birthday = models.DateField()

    def __str__(self):
        return self.last_name


class Genre(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class Film(models.Model):
    director = models.ForeignKey(Director, on_delete=models.CASCADE, null=True)
    genres = models.ManyToManyField(Genre)
    title = models.CharField(max_length=255)
    description = models.TextField(null=True, blank=True)
    rating = models.FloatField(validators=[MinValueValidator(1), MaxValueValidator(10)])
    release_year = models.IntegerField()
    is_hit = models.BooleanField(default=True)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    def genre_names(self):
        return [i.name for i in self.genres.all()]
