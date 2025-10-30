import pytest
from api.user_api import UserAPI
import random
import string


class TestUserAPI:
    """
    Класс для тестирования User API.
    Тестирует все 4 запроса: CREATE, GET, UPDATE, DELETE.
    """

    @pytest.fixture(scope='class')
    def user_api(self):
        """Фикстура для создания экземпляра UserAPI."""
        return UserAPI()

    @pytest.fixture
    def random_username(self):
        """Фикстура для генерации случайного имени пользователя."""
        return 'testuser_' + ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))

    @pytest.fixture
    def user_data(self, random_username):
        """Фикстура для создания тестовых данных пользователя."""
        return {
            "id": random.randint(1000, 9999),
            "username": random_username,
            "firstName": "Igor",
            "lastName": "Testov",
            "email": f"{random_username}@test.com",
            "password": "password123",
            "phone": "+79991234567",
            "userStatus": 1
        }

    def test_01_create_user(self, user_api, user_data):
        """
        Тест 1: Создание нового пользователя.
        Проверяет POST /user
        """
        print(f"\nСоздаем пользователя: {user_data['username']}")
        
        response = user_api.create_user(user_data)
        
        # Проверки
        assert response is not None, "Ответ не должен быть пустым"
        assert 'message' in response or 'code' in response, "Ответ должен содержать message или code"
        
        print(f"✅ Пользователь успешно создан")

    def test_02_get_user_by_username(self, user_api, user_data):
        """
        Тест 2: Получение пользователя по имени.
        Проверяет GET /user/{username}
        """
        # Сначала создаем пользователя
        user_api.create_user(user_data)
        username = user_data['username']
        
        print(f"\nПолучаем пользователя: {username}")
        
        response = user_api.get_user_by_username(username)
        
        # Проверки
        assert response is not None, "Ответ не должен быть пустым"
        assert response['username'] == username, f"Ожидалось username={username}, получено {response.get('username')}"
        assert response['firstName'] == user_data['firstName'], "Имя не совпадает"
        assert response['email'] == user_data['email'], "Email не совпадает"
        
        print(f"✅ Пользователь успешно получен")

    def test_03_update_user(self, user_api, user_data):
        """
        Тест 3: Обновление данных пользователя.
        Проверяет PUT /user/{username}
        """
        # Сначала создаем пользователя
        user_api.create_user(user_data)
        username = user_data['username']
        
        # Обновленные данные
        updated_data = user_data.copy()
        updated_data['firstName'] = "IgorUpdated"
        updated_data['email'] = f"updated_{username}@test.com"
        
        print(f"\nОбновляем пользователя: {username}")
        
        response = user_api.update_user(username, updated_data)
        
        # Проверки
        assert response is not None, "Ответ не должен быть пустым"
        
        # Проверяем, что данные обновились
        updated_user = user_api.get_user_by_username(username)
        assert updated_user['firstName'] == "IgorUpdated", "Имя не обновилось"
        
        print(f"✅ Пользователь успешно обновлен")

    def test_04_delete_user(self, user_api, user_data):
        """
        Тест 4: Удаление пользователя.
        Проверяет DELETE /user/{username}
        """
        # Сначала создаем пользователя
        user_api.create_user(user_data)
        username = user_data['username']
        
        print(f"\nУдаляем пользователя: {username}")
        
        response = user_api.delete_user(username)
        
        # Проверки
        assert response is not None, "Ответ не должен быть пустым"
        assert 'message' in response or username in str(response), "Ответ должен содержать сообщение об удалении"
        
        print(f"✅ Пользователь успешно удален")