# Hotels

Учебный проект с микросервисной структурой.

Репозиторий содержит несколько сервисов и `docker-compose.yml` для их совместного запуска.

## Структура проекта
Hotels/
├─ booking_svc/
├─ hotel_svc/
├─ notification_svc/
├─ user_svc/
├─ docker-compose.yml
└─ .env

## Сервисы

В проекте присутствуют следующие сервисы:
- `user_svc` - аккаунты/аутентификация
- `hotel_svc` - списки отелей/номеров
- `booking_svc` - бронирование комнат
- `notification_svc` - уведомления

## Стек технологий

- Python
- Docker
- Docker Compose
- Mako (шаблоны)


Назначение и API сервисов описываются в их исходном коде.

## Запуск

Проект запускается с помощью Docker Compose.

```bash
git clone https://github.com/Emil-Kiselev/Hotels.git
cd Hotels
docker compose up --build


