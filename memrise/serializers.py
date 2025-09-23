from rest_framework import serializers
from .models import User, Course, Language, Lesson, Word


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            "id",
            "first_name",
            "last_name",
            "username",
            "points",
            "to_learn_per",
            "to_review_per",
            "to_speed_per",
            "to_difficult_per",
        ]
        read_only_fields = ["id", "points", "to_learn_per", "to_review_per", "to_speed_per", "to_difficult_per"]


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
    lesson_id = serializers.PrimaryKeyRelatedField(
        source="lesson",
        queryset=Lesson.objects.all()
    )

    class Meta:
        model = Word
        fields = [
            "id",
            "name",
            "translation",
            "literal",
            "pronunciation",
            "part_of_speech",
            "gender",
            "mems",
            "progress",
            "is_difficult",
            "is_ignored",
            "time_til_review",
            "lesson_id"
        ]

class CreateWordSerializer(serializers.ModelSerializer):
    class Meta:
        model = Word
        fields = [
            "name",
            "translation",
            "literal",
            "pronunciation",
            "part_of_speech",
            "gender",
            "mems",
            "progress",
            "is_difficult",
            "is_ignored",
            "time_til_review",
            "lesson"
        ]

class UpdateWordSerializer(serializers.ModelSerializer):
    class Meta:
        model = Word
        fields = [
            "name",
            "translation",
            "literal",
            "pronunciation",
            "part_of_speech",
            "gender",
            "mems",
            "progress",
            "is_difficult",
            "is_ignored",
            "time_til_review",
            "lesson"
        ]
        extra_kwargs = {
            "name": {"required": False},
            "translation": {"required": False},
            "literal": {"required": False},
            "pronunciation": {"required": False},
            "part_of_speech": {"required": False},
            "gender": {"required": False},
            "mems": {"required": False},
            "progress": {"required": False},
            "is_difficult": {"required": False},
            "is_ignored": {"required": False},
            "time_til_review": {"required": False},
            "lesson": {"required": False},
        }


class LessonSerializer(serializers.ModelSerializer):
    words = WordSerializer(many=True, read_only=True)
    course_id = serializers.PrimaryKeyRelatedField(
        source="course",
        read_only=True
    )

    class Meta:
        model = Lesson
        fields = ["id", "name", "lesson_index", "words", "course_id"]

class CreateLessonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = ["name", "lesson_index", "course"]

class UpdateLessonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = ["name", "lesson_index", "course"]
        extra_kwargs = {
            "name": {"required": False},
            "lesson_index": {"required": False},
            "course": {"required": False},
        }