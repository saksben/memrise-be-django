from django.core.management.base import BaseCommand
from django.contrib.auth.hashers import make_password
from ...models import User, Language, Course, Lesson, Word

class Command(BaseCommand):
    help = "Seeds the database with initial data"

    def handle(self, *args, **options):
        # Seed Languages
        if Language.objects.count() == 0:
            english = Language.objects.create(name="English (US)", slug="english-us")
            spanish = Language.objects.create(name="Spanish (Mexico)", slug="spanish-mexico")
            french = Language.objects.create(name="French", slug="french")
            chinese = Language.objects.create(name="Chinese (Simplified)", slug="chinese-simplified")
            self.stdout.write(self.style.SUCCESS("Seeded Languages"))

        # Seed Users
        if User.objects.count() == 0:
            admin = User.objects.create(
                firstName="Admin",
                lastName="User",
                username="admin",
                password=make_password("password"),  # Hash password
            )
            demo = User.objects.create(
                firstName="Demo",
                lastName="User",
                username="demo",
                password=make_password("password"),
            )
            self.stdout.write(self.style.SUCCESS("Seeded Users"))

        # Seed Courses
        if Course.objects.count() == 0:
            french = Language.objects.get(slug="french")
            english = Language.objects.get(slug="english-us")
            admin = User.objects.get(username="admin")

            Course.objects.create(
                name="French 1",
                slug="french-1",
                description="Learn the fundamentals of French.",
                author=admin,
                knownLanguage=english,
                learnLanguage=french
            )
            Course.objects.create(
                name="French 2",
                slug="french-2",
                description="Learn enough about French to get around France.",
                author=admin,
                knownLanguage=english,
                learnLanguage=french
            )
            Course.objects.create(
                name="French 3",
                slug="french-3",
                description="Now that you know the basics of French, learn how to make conversation in French.",
                author=admin,
                knownLanguage=english,
                learnLanguage=french
            )
            self.stdout.write(self.style.SUCCESS("Seeded Courses"))

        # Seed Lessons
        if Lesson.objects.count() == 0:
            french_course = Course.objects.get(slug="french-1")
            Lesson.objects.create(name="Launchpad!", lessonIndex=1, course=french_course)
            Lesson.objects.create(name="I Come in Peace", lessonIndex=2, course=french_course)
            Lesson.objects.create(name="Being Human", lessonIndex=3, course=french_course)
            self.stdout.write(self.style.SUCCESS("Seeded Lessons"))

        # Seed Words
        if Word.objects.count() == 0:
            french_course = Course.objects.get(slug="french-1")
            first = Lesson.objects.get(name="Launchpad!", course=french_course)
            second = Lesson.objects.get(name="I Come in Peace", course=french_course)
            third = Lesson.objects.get(name="Being Human", course=french_course)

            Word.objects.bulk_create([
                Word(name="salut", translation="hi", lesson=first),
                Word(name="quoi de neuf ?", translation="what's up?", lesson=first),
                Word(name="allons-y !", translation="let's go!", lesson=first),
                Word(name="santé !", translation="bottoms up!", lesson=first),

                Word(name="ça", translation="it; this; that", lesson=second),
                Word(name="comment", translation="how", lesson=second),
                Word(name="comment ça va ?", translation="how are you?", lesson=second),
                Word(name="très", translation="very", lesson=second),

                Word(name="content", translation="happy", lesson=third),
                Word(name="triste", translation="sad", lesson=third),
                Word(name="en colère", translation="angry", lesson=third),
                Word(name="malade", translation="sick", lesson=third),
            ])
            self.stdout.write(self.style.SUCCESS("Seeded Words"))

        self.stdout.write(self.style.SUCCESS("Database seeding complete!"))
