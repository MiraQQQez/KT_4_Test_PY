from api.base_request import BaseRequest
from typing import Dict, Any


class StoreAPI(BaseRequest):
    """
    Класс для работы с API магазина PetStore.
    Наследует BaseRequest и реализует методы для работы с заказами.
    """

    def __init__(self, base_url: str = 'https://petstore.swagger.io/v2'):
        """
        Инициализация StoreAPI.
        
        Args:
            base_url (str): Базовый URL API PetStore
        """
        super().__init__(base_url)
        self.endpoint = 'store'

    def get_inventory(self) -> Any:
        """
        Запрос 1: Получение инвентаря магазина.
        GET /store/inventory
        Возвращает количество питомцев по статусам.
        
        Returns:
            Any: Словарь с количеством питомцев по статусам
        """
        return self.get(f'{self.endpoint}/inventory')

    def place_order(self, order_data: Dict) -> Any:
        """
        Запрос 2: Создание заказа на питомца.
        POST /store/order
        
        Args:
            order_data (Dict): Данные заказа
                {
                    "id": 0,
                    "petId": 0,
                    "quantity": 0,
                    "shipDate": "2024-10-30T12:00:00.000Z",
                    "status": "placed",
                    "complete": true
                }
                
        Returns:
            Any: Данные созданного заказа
        """
        return self.post(f'{self.endpoint}/order', json_data=order_data)

    def get_order_by_id(self, order_id: int) -> Any:
        """
        Запрос 3: Получение заказа по ID.
        GET /store/order/{orderId}
        
        Args:
            order_id (int): ID заказа
            
        Returns:
            Any: Данные заказа
        """
        return self.get(f'{self.endpoint}/order', endpoint_id=str(order_id))

    def delete_order(self, order_id: int) -> Any:
        """
        Запрос 4: Удаление заказа.
        DELETE /store/order/{orderId}
        
        Args:
            order_id (int): ID заказа для удаления
            
        Returns:
            Any: Ответ от сервера
        """
        return self.delete(f'{self.endpoint}/order', endpoint_id=str(order_id))