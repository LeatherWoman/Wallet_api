# Wallet API

RESTful API для управления электронными кошельками, построенное на Django

## Функции

- Создание кошельков
- Пополнение и снятие средств  
- Просмотр баланса

## Установка и запуск

### Клонируйте репозиторий

git clone https://github.com/LeatherWoman/Wallet_api.git
cd Wallet_api

### Создайте виртуальное окружение 

### Запустите проект с помощью Docker Compose

Убедитесь что включен Docker Desktop

docker-compose up --build

Проверьте что запустились база данных и приложение

### Примените миграции

docker-compose exec web python manage.py migrate

### Создайте суперпользователя для взаимодействия с админ панелью

docker-compose exec web python manage.py createsuperuser

## Эндпоинты

GET /api/v1/health/

GET /api/v1/wallets/{uuid}/

POST /api/v1/wallets/{uuid}/operation/

Тело для пост запроса:

{
    "operation_type": "DEPOSIT" or "WITHDRAW",
    "amount": 1000
}

## Тестирование

docker-compose exec web python manage.py test wallet_app.tests -v 2