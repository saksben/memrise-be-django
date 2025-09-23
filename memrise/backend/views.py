from rest_framework import viewsets
from django.shortcuts import get_object_or_404

from .models import User, Course, Language, Lesson, Word
from .serializers import (
    UserSerializer,
    CreateUserSerializer,
    UpdateUserSerializer,
    CourseSerializer,
    CreateCourseSerializer,
    UpdateCourseSerializer,
    LanguageSerializer,
    LessonSerializer,
    CreateLessonSerializer,
    UpdateLessonSerializer,
    WordSerializer,
    CreateWordSerializer,
    UpdateWordSerializer
)


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()

    def get_serializer_class(self):
        if self.action == "create":
            return CreateUserSerializer
        elif self.action in ["update", "partial_update"]:
            return UpdateUserSerializer
        return UserSerializer


class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()

    def get_serializer_class(self):
        if self.action == "create":
            return CreateCourseSerializer
        elif self.action in ["update", "partial_update"]:
            return UpdateCourseSerializer
        return CourseSerializer


class LanguageViewSet(viewsets.ModelViewSet):
    queryset = Language.objects.all()
    serializer_class = LanguageSerializer


class LessonViewSet(viewsets.ModelViewSet):
    queryset = Lesson.objects.all()

    def get_serializer_class(self):
        if self.action == "create":
            return CreateLessonSerializer
        elif self.action in ["update", "partial_update"]:
            return UpdateLessonSerializer
        return LessonSerializer


class WordViewSet(viewsets.ModelViewSet):
    queryset = Word.objects.all()

    def get_serializer_class(self):
        if self.action == "create":
            return CreateWordSerializer
        elif self.action in ["update", "partial_update"]:
            return UpdateWordSerializer
        return WordSerializer
