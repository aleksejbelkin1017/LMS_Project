from datetime import timedelta
from celery import shared_task
from django.utils import timezone
from django.contrib.auth import get_user_model

User = get_user_model()


@shared_task
def block_inactive_users():
    """
    Блокирует пользователей, которые не заходили более 30 дней.
    """
    # Вычисляем дату, которая была 30 дней назад
    one_month_ago = timezone.now() - timedelta(days=30)

    # Ищем активных пользователей, у которых last_login меньше этой даты
    # Исключаем суперпользователей, чтобы случайно не заблокировать админа
    inactive_users = User.objects.filter(
        is_active=True,
        is_superuser=False
    ).filter(
        last_login__lt=one_month_ago
    )

    count = inactive_users.count()

    if count > 0:
        # Обновляем всех найденных пользователей батчем (одним запросом)
        inactive_users.update(is_active=False)
        return f"Заблокировано {count} пользователей."

    return "Нет пользователей для блокировки."
