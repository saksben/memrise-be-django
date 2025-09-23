from rest_framework import serializers
from .models import User, Course, Language, Lesson


class CreateUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            "first_name",
            "last_name",
            "points",
            "username",
            "password",
            "to_learn_per",
            "to_review_per",
            "to_speed_per",
            "to_difficult_per",
        ]
        extra_kwargs = {
            "password": {"write_only": True},
            "points": {"required": False},
            "to_learn_per": {"required": False},
            "to_review_per": {"required": False},
            "to_speed_per": {"required": False},
            "to_difficult_per": {"required": False},
        }


class UpdateUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            "first_name",
            "last_name",
            "points",
            "password",
            "to_learn_per",
            "to_review_per",
            "to_speed_per",
            "to_difficult_per",
        ]
        extra_kwargs = {"password": {"write_only": True, "required": False}}


class CreateCourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = [
            "id",
            "name",
            "slug",
            "description",
            "author",
            "known_language",
            "learn_language",
        ]


class UpdateCourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = [
            "name",
            "slug",
            "description",
            "author",
            "known_language",
            "learn_language",
        ]


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = "__all__"


class LanguageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Language
        fields = ["id", "name", "slug"]


class WordSerializer(serializers.ModelSerializer):
    class Meta:
        model = Word
        fields = ["id", "text", "translation", "lesson"]


class LessonSerializer(serializers.ModelSerializer):
    words = WordSerializer(many=True, read_only=True)

    class Meta:
        model = Lesson
        fields = ["id", "name", "lesson_index", "course", "words"]
