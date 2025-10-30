from api.base_request import BaseRequest
from typing import Dict, List, Any


class UserAPI(BaseRequest):
    """
    Класс для работы с API пользователей PetStore.
    Наследует BaseRequest и реализует методы для работы с пользователями.
    """

    def __init__(self, base_url: str = 'https://petstore.swagger.io/v2'):
        """
        Инициализация UserAPI.
        
        Args:
            base_url (str): Базовый URL API PetStore
        """
        super().__init__(base_url)
        self.endpoint = 'user'

    def create_user(self, user_data: Dict) -> Any:
        """
        Запрос 1: Создание нового пользователя.
        POST /user
        
        Args:
            user_data (Dict): Данные пользователя
                {
                    "id": 0,
                    "username": "string",
                    "firstName": "string",
                    "lastName": "string",
                    "email": "string",
                    "password": "string",
                    "phone": "string",
                    "userStatus": 0
                }
                
        Returns:
            Any: Ответ от сервера
        """
        return self.post(self.endpoint, json_data=user_data)

    def get_user_by_username(self, username: str) -> Any:
        """
        Запрос 2: Получение пользователя по имени.
        GET /user/{username}
        
        Args:
            username (str): Имя пользователя
            
        Returns:
            Any: Данные пользователя
        """
        return self.get(self.endpoint, endpoint_id=username)

    def update_user(self, username: str, user_data: Dict) -> Any:
        """
        Запрос 3: Обновление данных пользователя.
        PUT /user/{username}
        
        Args:
            username (str): Имя пользователя
            user_data (Dict): Обновленные данные пользователя
            
        Returns:
            Any: Ответ от сервера
        """
        return self.put(self.endpoint, json_data=user_data, endpoint_id=username)

    def delete_user(self, username: str) -> Any:
        """
        Запрос 4: Удаление пользователя.
        DELETE /user/{username}
        
        Args:
            username (str): Имя пользователя для удаления
            
        Returns:
            Any: Ответ от сервера
        """
        return self.delete(self.endpoint, endpoint_id=username)