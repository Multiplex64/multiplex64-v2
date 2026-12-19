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

    @property
    def description(self) -> str:
        descriptions = {
            self.NONE: "Uncategorized posts.",
            self.CALIFORNIA: "Posts about California places, news, and life.",
            self.MUX64: "Projects and notes related to Multiplex64.",
            self.EMBEDDED: "Microcontrollers, firmware, and hardware.",
            self.SOFTWARE: "Programming, tools, and application development.",
            self.MATH: "Math concepts, proofs, and problem solving.",
            self.WEB: "Web technologies, protocols, and the internet.",
            self.ART: "Visual design, drawing, and creative work.",
            self.USA: "Topics centered on the United States.",
            self.EHS: "Updates and posts for Emerald High School.",
            self.CYBER: "Security, networking, and defensive practices.",
        }
        return descriptions.get(self, "")


class Post(models.Model):
    title = models.CharField(max_length=100)
    category = models.IntegerField(
        choices=Category.choices,
        default=Category.NONE,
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
