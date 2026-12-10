from django.db import models


class StatusChoices(models.TextChoices):
    ACTIVE = 'active', 'Active'
    INACTIVE = 'inactive', 'Inactive'


class AboutMe(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    profile_pic = models.ImageField(upload_to='profile_pics', null=True, blank=True)
    keywords = models.CharField(max_length=200)
    email = models.EmailField()
    linkedin = models.URLField()
    github = models.URLField()
    contact_number = models.CharField(max_length=15)

    def __str__(self):
        return self.name


class Skill(models.Model):
    name = models.CharField(max_length=100)

    status = models.CharField(
        max_length=50,
        choices=StatusChoices.choices,
        default=StatusChoices.ACTIVE
    )

    def __str__(self):
        return self.name


class Project(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    technologies = models.CharField(max_length=200)
    project_link = models.URLField()

    status = models.CharField(
        max_length=50,
        choices=StatusChoices.choices,
        default=StatusChoices.ACTIVE
    )

    def __str__(self):
        return self.title


class Achievement(models.Model):
    achievement_text = models.CharField(max_length=300)

    def __str__(self):
        return self.achievement_text


class Education(models.Model):
    qualification = models.CharField(max_length=100)

    def __str__(self):
        return self.qualification