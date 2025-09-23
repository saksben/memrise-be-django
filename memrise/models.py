from django.db import models
from django.contrib.auth.hashers import make_password
from django.utils import timezone


class User(models.Model):
    first_name = models.CharField(max_length=150, blank=True, null=True)
    last_name = models.CharField(max_length=150, blank=True, null=True)

    points = models.IntegerField(default=0)

    username = models.CharField(max_length=150, unique=True)
    password = models.CharField(max_length=255)

    to_learn_per = models.IntegerField(default=5)
    to_review_per = models.IntegerField(default=25)
    to_speed_per = models.IntegerField(default=100)
    to_difficult_per = models.IntegerField(default=5)

    def save(self, *args, **kwargs):
        # Hash password
        if self.password and not self.password.startswith("pbkdf2_"):
            self.password = make_password(self.password)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.username


class Course(models.Model):
    name = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True, null=True)

    # Relations
    author = models.ForeignKey(
        "User",
        on_delete=models.CASCADE,
        related_name="created_courses"
    )

    students = models.ManyToManyField(
        "User",
        related_name="courses",
        blank=True
    )

    known_language = models.ForeignKey(
        "Language",
        on_delete=models.CASCADE,
        related_name="known_courses"
    )

    learn_language = models.ForeignKey(
        "Language",
        on_delete=models.CASCADE,
        related_name="learned_courses"
    )

    def __str__(self):
        return f"{self.name} ({self.slug})"


class Language(models.Model):
    name = models.CharField(max_length=255, unique=True)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name
    

class Lesson(models.Model):
    name = models.CharField(max_length=255)
    lesson_index = models.IntegerField()

    course = models.ForeignKey(
        "Course", 
        related_name="lessons", 
        on_delete=models.CASCADE
    )

    def __str__(self):
        return f"{self.name} (Course {self.course_id})"
    

class Word(models.Model):
    name = models.CharField(max_length=255)
    translation = models.CharField(max_length=255, blank=True, null=True)
    literal = models.CharField(max_length=255, blank=True, null=True)
    pronunciation = models.CharField(max_length=255, blank=True, null=True)
    part_of_speech = models.CharField(max_length=50, blank=True, null=True)
    gender = models.CharField(max_length=50, blank=True, null=True)
    mems = models.TextField(blank=True, null=True)  # JSON as string

    progress = models.IntegerField(default=0)
    is_difficult = models.BooleanField(default=False)
    is_ignored = models.BooleanField(default=False)
    time_til_review = models.DateTimeField(blank=True, null=True)

    # Relations
    lesson = models.ForeignKey(
        "Lesson",
        related_name="words",
        on_delete=models.CASCADE
    )

    def __str__(self):
        return f"{self.name} ({self.lesson.name})"