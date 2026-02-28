from django.db import models

# Create your models here.

class Source(models.Model):
    SOURCE_TYPES = (
        ("github", "GitHub"),
        ("medium", "Medium"),
        ("substack", "Substack"),
        ("directory", "Directory"),
        ("aggregator", "Aggregator"),
    )

    name = models.CharField(max_length=200)
    url = models.URLField()
    source_type = models.CharField(max_length=50, choices=SOURCE_TYPES)
    active = models.BooleanField(default=True)

    def __str__(self):
        return  str(self.name)


class Prospect(models.Model):
    source = models.ForeignKey(Source, on_delete=models.CASCADE)

    domain = models.CharField(max_length=255)
    url = models.URLField()

    email = models.EmailField(null=True, blank=True)
    site_type = models.CharField(max_length=100, null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("domain", "source")

    def __str__(self):
        return str(self.domain)