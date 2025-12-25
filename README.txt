// генерируем данные 
python manage.py fill_db [ratio]

// далее в консоли питона(python ./manage.py shell) запускаем скрипт для подсчета лайков+ответов для вопросов и лайков для ответов
// это нужно для денормализации представления количества лайков+ответов

from questions.services import recalc_questions_content, recalc_answer_likes
q_updated = recalc_questions_content()
a_updated = recalc_answer_likes()
q_updated
a_updated