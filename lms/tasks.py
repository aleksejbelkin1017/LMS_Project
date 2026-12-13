from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings
from lms.models import Subscription


@shared_task
def send_course_update_email(course_id: int, course_name: str):
    """
    Отправляет письма всем подписчикам курса.
    """
    # Получаем всех подписчиков этого курса
    subscriptions = Subscription.objects.filter(course_id=course_id).select_related('user')

    # Собираем список email-адресов
    emails = [sub.user.email for sub in subscriptions if sub.user.email]

    if not emails:
        return "Нет подписчиков для отправки писем"

    subject = f"Обновление курса: {course_name}"

    message = f"""Здравствуйте!

Курс «{course_name}» был обновлен. Проверьте новые материалы на платформе.

С уважением, команда LMS."""

    # Отправляем письмо всем сразу
    send_mail(
        subject=subject,
        message=message,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=emails,
        fail_silently=True,
    )

    return f"Письма отправлены {len(emails)} подписчикам"
