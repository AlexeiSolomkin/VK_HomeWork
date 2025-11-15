# questions/management/commands/fill_db.py
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.db import transaction
from django.utils import timezone

from faker import Faker
import random
from itertools import islice

from questions.models import Profile, Tag, Question, Answer, QuestionLike, AnswerLike


fake = Faker()
BATCH = 5000  # размер пачки для bulk_create


def chunked(iterable, size):
    it = iter(iterable)
    while True:
        chunk = list(islice(it, size))
        if not chunk:
            return
        yield chunk


class Command(BaseCommand):
    help = "Fill DB with test data. Usage: python manage.py fill_db [ratio] [--reset]"

    def add_arguments(self, parser):
        parser.add_argument('ratio', nargs='?', type=int, default=1000,
                            help='коэффициент заполнения')
        parser.add_argument('--reset', action='store_true',
                            help='очистить данные перед заполнением')

    def handle(self, ratio, reset, *args, **kwargs):
        User = get_user_model()

        n_users     = ratio
        n_questions = ratio * 10
        n_answers   = ratio * 100
        n_tags      = ratio
        n_votes     = ratio * 200  # суммарно лайков

        self.stdout.write(self.style.MIGRATE_HEADING(
            f'users={n_users}, questions={n_questions}, answers={n_answers}, tags={n_tags}, likes={n_votes}'
        ))

        if reset:
            self.stdout.write('Удаляю старые данные...')
            AnswerLike.objects.all().delete()
            QuestionLike.objects.all().delete()
            # ManyToMany связи
            Question.tags.through.objects.all().delete()
            Answer.objects.all().delete()
            Question.objects.all().delete()
            Tag.objects.all().delete()
            # Профили можно пересоздать для всех пользователей без профиля
            Profile.objects.all().delete()
            # Пользователей обычно не трогаем (оставим суперпользователя и т.п.)

        # 1) Users (быстро: с одним заранее посчитанным хешем пароля)
        self.stdout.write('Создаю пользователей...')
        from django.contrib.auth.hashers import make_password
        hashed_pwd = make_password('TestPass123!')

        users = [
            User(
                username=f'u_{i}_{fake.unique.pystr(min_chars=4, max_chars=4)}',
                email=fake.unique.email(),
                password=hashed_pwd,
                is_active=True,
            )
            for i in range(n_users)
        ]
        for batch in chunked(users, BATCH):
            User.objects.bulk_create(batch, ignore_conflicts=True)

        # Профили для тех, у кого их ещё нет
        self.stdout.write('Создаю профили...')
        no_profile_ids = list(
            User.objects.filter(profile__isnull=True).values_list('id', flat=True)
        )
        profiles = [Profile(user_id=uid, description=fake.sentence())
                    for uid in no_profile_ids]
        for batch in chunked(profiles, BATCH):
            Profile.objects.bulk_create(batch)

        user_ids = list(User.objects.values_list('id', flat=True))
        if not user_ids:
            self.stderr.write('Нет пользователей — прерываю.')
            return

        # 2) Tags
        self.stdout.write('Создаю теги...')
        tags = [Tag(name=f'tag_{i}') for i in range(n_tags)]
        for batch in chunked(tags, BATCH):
            Tag.objects.bulk_create(batch, ignore_conflicts=True)
        tag_ids = list(Tag.objects.values_list('id', flat=True))

        # 3) Questions
        self.stdout.write('Создаю вопросы...')
        questions = [
            Question(
                author_id=random.choice(user_ids),
                title=fake.sentence(nb_words=6),
                text='\n\n'.join(fake.paragraphs(nb=random.randint(1, 4))),
                created_at=fake.date_time_between(
                    start_date='-365d', end_date='now',
                    tzinfo=timezone.get_current_timezone()
                ),
                is_active=True,
            )
            for _ in range(n_questions)
        ]
        for batch in chunked(questions, BATCH):
            Question.objects.bulk_create(batch)

        question_ids = list(Question.objects.values_list('id', flat=True))

        # 3.1) Связи Question–Tag (M2M) через through-модель
        self.stdout.write('Привязываю теги к вопросам...')
        through = Question.tags.through
        buffer = []
        for qid in question_ids:
            k = random.randint(1, min(5, len(tag_ids)))  # 1..5 тегов на вопрос
            for tid in random.sample(tag_ids, k=k):
                buffer.append(through(question_id=qid, tag_id=tid))
            if len(buffer) >= BATCH * 5:
                through.objects.bulk_create(buffer, ignore_conflicts=True)
                buffer.clear()
        if buffer:
            through.objects.bulk_create(buffer, ignore_conflicts=True)

        # 4) Answers
        self.stdout.write('Создаю ответы...')
        answers_iter = (
            Answer(
                question_id=random.choice(question_ids),
                author_id=random.choice(user_ids),
                text='\n'.join(fake.paragraphs(nb=random.randint(1, 3))),
                created_at=fake.date_time_between(
                    start_date='-365d', end_date='now',
                    tzinfo=timezone.get_current_timezone()
                ),
                is_active=True,
            )
            for _ in range(n_answers)
        )
        for batch in chunked(answers_iter, BATCH):
            Answer.objects.bulk_create(batch)
        answer_ids = list(Answer.objects.values_list('id', flat=True))

        # 5) Likes (делим на вопросы и ответы, уникальность пары обеспечивает UniqueConstraint)
        self.stdout.write('Создаю лайки...')
        target_q = n_votes // 2
        target_a = n_votes - target_q

        created_q = 0
        while created_q < target_q:
            pairs = set()
            # делаем пачку уникальных пар в памяти
            for _ in range(BATCH * 5):
                pairs.add((random.choice(user_ids), random.choice(question_ids)))
                if len(pairs) >= BATCH:
                    break
            objs = [QuestionLike(user_id=u, question_id=q) for u, q in pairs]
            res = QuestionLike.objects.bulk_create(objs, ignore_conflicts=True, batch_size=BATCH)
            created_q += len(res)

        created_a = 0
        while created_a < target_a:
            pairs = set()
            for _ in range(BATCH * 5):
                pairs.add((random.choice(user_ids), random.choice(answer_ids)))
                if len(pairs) >= BATCH:
                    break
            objs = [AnswerLike(user_id=u, answer_id=a) for u, a in pairs]
            res = AnswerLike.objects.bulk_create(objs, ignore_conflicts=True, batch_size=BATCH)
            created_a += len(res)

        self.stdout.write(self.style.SUCCESS(
            f'Готово: users≈{n_users}, tags≈{n_tags}, questions≈{n_questions}, '
            f'answers≈{n_answers}, likes≈{created_q+created_a}'
        ))
