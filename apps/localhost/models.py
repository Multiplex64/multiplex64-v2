from django.db import models


class Category(models.IntegerChoices):
    NONE = 0, "None"
    CALIFORNIA = 31, "California"
    MUX64 = 64, "Multiplex64"
    EMBEDDED = 255, "Embedded Systems"
    SOFTWARE = 256, "Software"
    MATH = 314, "Mathematics"
    WEB = 404, "Internet"
    ART = 1618, "Art"
    USA = 1776, "United States"
    EHS = 3600, "Emerald High School"
    CYBER = 4096, "Cybersecurity"


class Post(models.Model):
    title = models.CharField(max_length=100)
    category = models.IntegerField(
        choices=Category.choices,
        default=Category.NONE,
    )
    description = models.CharField(max_length=100)
    content = models.TextField()

    def __str__(self):
        return self.title
