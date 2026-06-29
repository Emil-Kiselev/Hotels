# Hotels

Учебный проект с микросервисной структурой.

Репозиторий содержит несколько сервисов и `docker-compose.yml` для их совместного запуска.

## Структура проекта
client
  -> user_svc
  -> hotel_svc
  -> booking_svc
       -> user_svc
       -> hotel_svc
       -> Kafka
            -> notification_svc

## Сервисы

В проекте присутствуют следующие сервисы:
- `user_svc` - аккаунты/аутентификация
- `hotel_svc` - списки отелей/номеров
- `booking_svc` - бронирование комнат
- `notification_svc` - уведомления

## Стек технологий

- Python 3.12
- FastAPI
- PostgreSQL
- SQLAlchemy async
- Alembic
- Docker, Docker Compose
- aiohttp
- Kafka, aiokafka
- JWT auth


Назначение и API сервисов описываются в их исходном коде.

## Запуск

Проект запускается с помощью Docker Compose.

```bash
git clone https://github.com/Emil-Kiselev/Hotels.git
cd Hotels
docker compose up --build


