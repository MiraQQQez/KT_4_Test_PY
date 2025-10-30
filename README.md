# KT_4_Test_PY - API Тестирование PetStore

Проект для тестирования API PetStore с использованием pytest и requests.

## 📋 Описание

Проект реализует тестирование REST API PetStore (https://petstore.swagger.io/):

### User API (Пользователи)
1. **POST /user** - Создание пользователя
2. **GET /user/{username}** - Получение пользователя
3. **PUT /user/{username}** - Обновление пользователя
4. **DELETE /user/{username}** - Удаление пользователя

### Store API (Магазин)
1. **GET /store/inventory** - Получение инвентаря
2. **POST /store/order** - Создание заказа
3. **GET /store/order/{orderId}** - Получение заказа
4. **DELETE /store/order/{orderId}** - Удаление заказа

## 🚀 Установка

### Клонирование репозитория
```bash
git clone <your-repo-url>
cd KT_4_Test_PY
```

### Создание виртуального окружения
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# Linux/Mac
python3 -m venv .venv
source .venv/bin/activate
```

### Установка зависимостей
```bash
pip install -r requirements.txt
```

## 🧪 Запуск тестов

```bash
# Запуск всех тестов
pytest -v

# Запуск только User API тестов
pytest tests/test_user_api.py -v

# Запуск только Store API тестов
pytest tests/test_store_api.py -v

# Запуск с покрытием
pytest --cov=api --cov-report=html

# Запуск конкретного теста
pytest tests/test_user_api.py::TestUserAPI::test_01_create_user -v -s
```

## 📁 Структура проекта

```
KT_4_Test_PY/
├── api/
│   ├── __init__.py
│   ├── base_request.py      # Базовый класс для HTTP запросов
│   ├── user_api.py           # API для работы с пользователями
│   └── store_api.py          # API для работы с магазином
├── tests/
│   ├── __init__.py
│   ├── test_user_api.py      # Тесты для User API
│   └── test_store_api.py     # Тесты для Store API
├── requirements.txt
└── README.md
```

## 🛠️ Архитектура

### BaseRequest
Базовый класс, который предоставляет:
- Методы для GET, POST, PUT, DELETE запросов
- Автоматическое логирование запросов и ответов
- Обработку ошибок
- Управление сессиями

### UserAPI
Наследует BaseRequest и реализует 4 метода:
- `create_user(user_data)` - создание пользователя
- `get_user_by_username(username)` - получение пользователя
- `update_user(username, user_data)` - обновление пользователя
- `delete_user(username)` - удаление пользователя

### StoreAPI
Наследует BaseRequest и реализует 4 метода:
- `get_inventory()` - получение инвентаря
- `place_order(order_data)` - создание заказа
- `get_order_by_id(order_id)` - получение заказа
- `delete_order(order_id)` - удаление заказа

## ✨ Особенности

### Фикстуры pytest
- `user_api` - экземпляр UserAPI
- `store_api` - экземпляр StoreAPI
- `random_username` - генерация случайного username
- `user_data` - тестовые данные пользователя
- `order_data` - тестовые данные заказа

### Логирование
Каждый запрос логируется с информацией:
- URL запроса
- Статус код
- Тело ответа

### ООП подход
- Все API методы инкапсулированы в классы
- Наследование от базового класса
- Четкое разделение ответственности

## 📊 Пример использования

```python
from api.user_api import UserAPI
from api.store_api import StoreAPI

# Работа с пользователями
user_api = UserAPI()

user_data = {
    "id": 12345,
    "username": "testuser",
    "firstName": "Igor",
    "lastName": "Test",
    "email": "test@example.com",
    "password": "password123",
    "phone": "+79991234567",
    "userStatus": 1
}

# Создание пользователя
user_api.create_user(user_data)

# Получение пользователя
user = user_api.get_user_by_username("testuser")

# Работа с заказами
store_api = StoreAPI()

# Получение инвентаря
inventory = store_api.get_inventory()

# Создание заказа
order_data = {
    "id": 1,
    "petId": 10,
    "quantity": 2,
    "status": "placed",
    "complete": True
}
order = store_api.place_order(order_data)
```

## 📝 Тестовое покрытие

| Модуль | Тестов | Описание |
|--------|--------|------------|
| test_user_api.py | 4 | CRUD операции с пользователями |
| test_store_api.py | 5 | Работа с заказами + интеграционный тест |
| **Всего** | **9** | |

## 🔧 Технологии

- **Python 3.13+**
- **requests 2.31.0** - HTTP библиотека
- **pytest 7.4.3** - фреймворк для тестирования
- **pytest-cov 4.1.0** - плагин для покрытия кода

## 👨‍💻 Автор

Игорь Силин

## 📝 Лицензия

MIT

## 🔗 Полезные ссылки

- [PetStore API Documentation](https://petstore.swagger.io/)
- [Swagger UI](https://petstore.swagger.io/)
- [Pytest Documentation](https://docs.pytest.org/)
- [Requests Documentation](https://requests.readthedocs.io/)