"""
URL configuration for memrise project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserViewSet, CourseViewSet, LanguageViewSet, LessonViewSet, WordViewSet

router = DefaultRouter()
router.register(r'users', UserViewSet, basename='user')
router.register(r'courses', CourseViewSet, basename='course')
router.register(r'languages', LanguageViewSet, basename='language')
router.register(r'lessons', LessonViewSet, basename='lesson')
router.register(r'words', WordViewSet, basename='word')

# Manual CRUD to conform to frontend
manual_crud = [
    # Users
    path('users', UserViewSet.as_view({
        'get': 'list',
        'post': 'create',
    })),
    path('users/<int:pk>', UserViewSet.as_view({
        'get': 'retrieve',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy',
    })),

    # Courses
    path('courses', CourseViewSet.as_view({
        'get': 'list',
        'post': 'create',
    })),
    path('courses/<int:pk>', CourseViewSet.as_view({
        'get': 'retrieve',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy',
    })),

    # Languages
    path('languages', LanguageViewSet.as_view({
        'get': 'list',
        'post': 'create',
    })),
    path('languages/<int:pk>', LanguageViewSet.as_view({
        'get': 'retrieve',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy',
    })),

    # Lessons
    path('lessons', LessonViewSet.as_view({
        'get': 'list',
        'post': 'create',
    })),
    path('lessons/<int:pk>', LessonViewSet.as_view({
        'get': 'retrieve',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy',
    })),

    # Words
    path('words', WordViewSet.as_view({
        'get': 'list',
        'post': 'create',
    })),
    path('words/<int:pk>', WordViewSet.as_view({
        'get': 'retrieve',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy',
    })),
]

urlpatterns = [
    path('', include(router.urls)),
    *manual_crud,
]