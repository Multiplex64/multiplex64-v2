from django.db import models


class Category(models.IntegerChoices):
    MUX64 = 64, "Multiplex64"
    EE = 255, "Hardware"
    CS = 256, "Software"
    DEV = 314, "Multiplex64Dev"
    WEB = 404, "Web"
    COMMUNITY = 3600, "Local Community"

    @property
    def description(self) -> str:
        descriptions = {
            self.MUX64: "Projects and notes related to Multiplex64.",
            self.EE: "Microcontrollers, hardware, and electronics.",
            self.CS: "Software engineering, programming languages.",
            self.DEV: "The developer's current projects and news.",
            self.WEB: "Web development, the internet, browsers, and more web stuff.",
            self.COMMUNITY: "Stuff surrounding the developer's community in the Bay Area, CA.",
        }
        return descriptions.get(self, "")


class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name


class Post(models.Model):
    title = models.CharField(max_length=100)
    category = models.IntegerField(
        choices=Category.choices,
        default=Category.MUX64,
    )
    tags = models.ManyToManyField(
        Tag,
        blank=True,
        related_name="posts",
    )
    description = models.CharField(max_length=100)
    content = models.TextField()
    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)

    @property
    def category_description(self) -> str:
        try:
            return Category(self.category).description
        except ValueError:
            return ""

    def __str__(self):
        return self.title
