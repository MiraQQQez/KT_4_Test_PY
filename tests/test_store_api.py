import pytest
from api.store_api import StoreAPI
import random
from datetime import datetime


class TestStoreAPI:
    """
    Класс для тестирования Store API.
    Тестирует все 4 запроса: GET inventory, POST order, GET order, DELETE order.
    """

    @pytest.fixture(scope='class')
    def store_api(self):
        """Фикстура для создания экземпляра StoreAPI."""
        return StoreAPI()

    @pytest.fixture
    def order_data(self):
        """Фикстура для создания тестовых данных заказа."""
        return {
            "id": random.randint(1, 10000),
            "petId": random.randint(1, 100),
            "quantity": random.randint(1, 5),
            "shipDate": datetime.now().isoformat() + "Z",
            "status": "placed",
            "complete": True
        }

    def test_01_get_inventory(self, store_api):
        """
        Тест 1: Получение инвентаря магазина.
        Проверяет GET /store/inventory
        """
        print("\nПолучаем инвентарь магазина")
        
        response = store_api.get_inventory()
        
        # Проверки
        assert response is not None, "Ответ не должен быть пустым"
        assert isinstance(response, dict), "Ответ должен быть словарем"
        
        # Инвентарь должен содержать различные статусы
        print(f"Инвентарь: {response}")
        print(f"✅ Инвентарь успешно получен")

    def test_02_place_order(self, store_api, order_data):
        """
        Тест 2: Создание заказа.
        Проверяет POST /store/order
        """
        print(f"\nСоздаем заказ с ID: {order_data['id']}")
        
        response = store_api.place_order(order_data)
        
        # Проверки
        assert response is not None, "Ответ не должен быть пустым"
        assert 'id' in response, "Ответ должен содержать ID заказа"
        assert response['petId'] == order_data['petId'], "petId не совпадает"
        assert response['quantity'] == order_data['quantity'], "quantity не совпадает"
        assert response['status'] == order_data['status'], "status не совпадает"
        
        print(f"✅ Заказ успешно создан с ID: {response['id']}")

    def test_03_get_order_by_id(self, store_api, order_data):
        """
        Тест 3: Получение заказа по ID.
        Проверяет GET /store/order/{orderId}
        """
        # Сначала создаем заказ
        created_order = store_api.place_order(order_data)
        order_id = created_order['id']
        
        print(f"\nПолучаем заказ с ID: {order_id}")
        
        response = store_api.get_order_by_id(order_id)
        
        # Проверки
        assert response is not None, "Ответ не должен быть пустым"
        assert response['id'] == order_id, f"Ожидался ID={order_id}, получен {response.get('id')}"
        assert response['petId'] == order_data['petId'], "petId не совпадает"
        assert response['quantity'] == order_data['quantity'], "quantity не совпадает"
        
        print(f"✅ Заказ успешно получен")

    def test_04_delete_order(self, store_api, order_data):
        """
        Тест 4: Удаление заказа.
        Проверяет DELETE /store/order/{orderId}
        """
        # Сначала создаем заказ
        created_order = store_api.place_order(order_data)
        order_id = created_order['id']
        
        print(f"\nУдаляем заказ с ID: {order_id}")
        
        response = store_api.delete_order(order_id)
        
        # Проверки
        assert response is not None, "Ответ не должен быть пустым"
        assert 'message' in response or str(order_id) in str(response), "Ответ должен содержать сообщение об удалении"
        
        print(f"✅ Заказ успешно удален")

    def test_05_integration_full_cycle(self, store_api):
        """
        Интеграционный тест: Полный цикл работы с заказом.
        Создание -> Получение -> Удаление
        """
        print("\n=== Интеграционный тест: полный цикл ===")
        
        # 1. Создаем заказ
        order_data = {
            "id": random.randint(10000, 99999),
            "petId": 123,
            "quantity": 2,
            "shipDate": datetime.now().isoformat() + "Z",
            "status": "placed",
            "complete": False
        }
        
        print(f"1. Создаем заказ...")
        created = store_api.place_order(order_data)
        order_id = created['id']
        assert created['petId'] == 123
        print(f"   ✅ Заказ создан с ID: {order_id}")
        
        # 2. Получаем заказ
        print(f"2. Получаем заказ...")
        retrieved = store_api.get_order_by_id(order_id)
        assert retrieved['id'] == order_id
        assert retrieved['petId'] == 123
        print(f"   ✅ Заказ получен")
        
        # 3. Удаляем заказ
        print(f"3. Удаляем заказ...")
        deleted = store_api.delete_order(order_id)
        assert deleted is not None
        print(f"   ✅ Заказ удален")
        
        print("\n=== Интеграционный тест завершен успешно ===")