from rest_framework import serializers
from .models import User, Course, Language, Lesson, Word


class UserSerializer(serializers.ModelSerializer):
    toLearnPer = serializers.IntegerField(source="to_learn_per", read_only=True)
    toReviewPer = serializers.IntegerField(source="to_review_per", read_only=True)
    toSpeedPer = serializers.IntegerField(source="to_speed_per", read_only=True)
    toDifficultPer = serializers.IntegerField(source="to_difficult_per", read_only=True)
    firstName = serializers.CharField(source="first_name", read_only=True)
    lastName = serializers.CharField(source="last_name", read_only=True)

    class Meta:
        model = User
        fields = [
            "id",
            "firstName",
            "lastName",
            "username",
            "points",
            "toLearnPer",
            "toReviewPer",
            "toSpeedPer",
            "toDifficultPer",
        ]


class CreateUserSerializer(serializers.ModelSerializer):
    toLearnPer = serializers.IntegerField(source="to_learn_per", required=False)
    toReviewPer = serializers.IntegerField(source="to_review_per", required=False)
    toSpeedPer = serializers.IntegerField(source="to_speed_per", required=False)
    toDifficultPer = serializers.IntegerField(source="to_difficult_per", required=False)
    firstName = serializers.IntegerField(source="first_name", required=True)
    lastName = serializers.IntegerField(source="last_name", required=True)

    class Meta:
        model = User
        fields = [
            "firstName",
            "lastName",
            "username",
            "password",
            "toLearnPer",
            "toReviewPer",
            "toSpeedPer",
            "toDifficultPer",
        ]
        extra_kwargs = {
            "password": {"write_only": True},
        }


class UpdateUserSerializer(serializers.ModelSerializer):
    toLearnPer = serializers.IntegerField(source="to_learn_per", required=False)
    toReviewPer = serializers.IntegerField(source="to_review_per", required=False)
    toSpeedPer = serializers.IntegerField(source="to_speed_per", required=False)
    toDifficultPer = serializers.IntegerField(source="to_difficult_per", required=False)
    firstName = serializers.IntegerField(source="first_name", required=True)
    lastName = serializers.IntegerField(source="last_name", required=True)

    class Meta:
        model = User
        fields = [
            "firstName",
            "lastName",
            "password",
            "toLearnPer",
            "toReviewPer",
            "toSpeedPer",
            "toDifficultPer",
        ]
        extra_kwargs = {"password": {"write_only": True, "required": False}}


class LanguageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Language
        fields = ["id", "name", "slug"]


class WordSerializer(serializers.ModelSerializer):
    lessonId = serializers.PrimaryKeyRelatedField(source="lesson", read_only=True)
    partOfSpeech = serializers.IntegerField(source="part_of_speech", read_only=True)
    isDifficult = serializers.IntegerField(source="is_difficult", read_only=True)
    isIgnored = serializers.IntegerField(source="is_ignored", read_only=True)
    timeTilReview = serializers.IntegerField(source="time_til_review", read_only=True)

    class Meta:
        model = Word
        fields = [
            "id",
            "name",
            "translation",
            "literal",
            "pronunciation",
            "partOfSpeech",
            "gender",
            "mems",
            "progress",
            "isDifficult",
            "isIgnored",
            "timeTilReview",
            "lessonId"
        ]
        extra_kwargs = {
            "partOfSpeech": {"source": "part_of_speech"},
            "isDifficult": {"source": "is_difficult"},
            "isIgnored": {"source": "is_ignored"},
            "timeTilReview": {"source": "time_til_review"},
        }


class CreateWordSerializer(serializers.ModelSerializer):
    lessonId = serializers.PrimaryKeyRelatedField(source="lesson", queryset=Lesson.objects.all())
    partOfSpeech = serializers.IntegerField(source="part_of_speech", required=False)
    isDifficult = serializers.IntegerField(source="is_difficult", required=False)
    isIgnored = serializers.IntegerField(source="is_ignored", required=False)
    timeTilReview = serializers.IntegerField(source="time_til_review", required=False)


    class Meta:
        model = Word
        fields = [
            "name",
            "translation",
            "literal",
            "pronunciation",
            "partOfSpeech",
            "gender",
            "mems",
            "progress",
            "isDifficult",
            "isIgnored",
            "timeTilReview",
            "lessonId",
        ]


class UpdateWordSerializer(serializers.ModelSerializer):
    lessonId = serializers.PrimaryKeyRelatedField(source="lesson", queryset=Lesson.objects.all(), required=False)
    partOfSpeech = serializers.IntegerField(source="part_of_speech", required=False)
    isDifficult = serializers.IntegerField(source="is_difficult", required=False)
    isIgnored = serializers.IntegerField(source="is_ignored", required=False)
    timeTilReview = serializers.IntegerField(source="time_til_review", required=False)

    class Meta:
        model = Word
        fields = [
            "name",
            "translation",
            "literal",
            "pronunciation",
            "partOfSpeech",
            "gender",
            "mems",
            "progress",
            "isDifficult",
            "isIgnored",
            "timeTilReview",
            "lessonId",
        ]
        extra_kwargs = {field: {"required": False} for field in fields}


class LessonSerializer(serializers.ModelSerializer):
    words = WordSerializer(many=True, read_only=True)
    courseId = serializers.PrimaryKeyRelatedField(
        source="course",
        read_only=True
    )
    lessonIndex = serializers.IntegerField(source="lesson_index", read_only=True)

    class Meta:
        model = Lesson
        fields = ["id", "name", "lessonIndex", "words", "courseId"]


class CreateLessonSerializer(serializers.ModelSerializer):
    courseId = serializers.PrimaryKeyRelatedField(source="course", queryset=Course.objects.all())
    lessonIndex = serializers.IntegerField(source="lesson_index", required=True)

    class Meta:
        model = Lesson
        fields = ["name", "lessonIndex", "courseId"]


class UpdateLessonSerializer(serializers.ModelSerializer):
    courseId = serializers.PrimaryKeyRelatedField(source="course", queryset=Course.objects.all(), required=False)
    lessonIndex = serializers.IntegerField(source="lesson_index", required=True)

    class Meta:
        model = Lesson
        fields = ["name", "lessonIndex", "courseId"]
        extra_kwargs = {field: {"required": False} for field in fields}


class CreateCourseSerializer(serializers.ModelSerializer):
    authorId = serializers.PrimaryKeyRelatedField(source="author", queryset=User.objects.all())
    knownLanguageId = serializers.PrimaryKeyRelatedField(source="known_language", queryset=Language.objects.all())
    learnLanguageId = serializers.PrimaryKeyRelatedField(source="learn_language", queryset=Language.objects.all())

    class Meta:
        model = Course
        fields = [
            "name",
            "slug",
            "description",
            "authorId",
            "knownLanguageId",
            "learnLanguageId",
        ]


class UpdateCourseSerializer(serializers.ModelSerializer):
    authorId = serializers.PrimaryKeyRelatedField(source="author", queryset=User.objects.all())
    knownLanguageId = serializers.PrimaryKeyRelatedField(source="known_language", queryset=Language.objects.all())
    learnLanguageId = serializers.PrimaryKeyRelatedField(source="learn_language", queryset=Language.objects.all())

    class Meta:
        model = Course
        fields = [
            "name",
            "slug",
            "description",
            "authorId",
            "knownLanguageId",
            "learnLanguageId",
        ]


class CourseSerializer(serializers.ModelSerializer):
    lessons = LessonSerializer(many=True, read_only=True)

    authorId = serializers.PrimaryKeyRelatedField(source="author", read_only=True)
    knownLanguageId = serializers.PrimaryKeyRelatedField(source="known_language", read_only=True)
    learnLanguageId = serializers.PrimaryKeyRelatedField(source="learn_language", read_only=True)

    class Meta:
        model = Course
        fields = [
            "id",
            "name",
            "slug",
            "description",
            "authorId",
            "students",
            "knownLanguageId",
            "learnLanguageId",
            "lessons",
        ]
