import os
import requests

class Waha:
    def __init__(self):
        
        self.__api_url = os.getenv('WAHA_API_URL', 'http://waha:3000')
        
        self.__api_key = os.getenv('WAHA_API_KEY')
        
        self.__headers = {
            'Content-Type': 'application/json',
            'X-Api-Key': self.__api_key,
        }

    def send_message(self, chat_id: str, message: str) -> None:
        url = f'{self.__api_url}/api/sendText'
        payload = {
            'session': 'default',
            'chatId': chat_id,
            'text': message,
        }
        requests.post(url, json=payload, headers=self.__headers, timeout=10)

    def get_history_messages(self, chat_id: str, limit: int = 5) -> list:
        url = f'{self.__api_url}/api/default/chats/{chat_id}/messages'
        params = {
            'limit': limit,
            'downloadMedia': 'false',
        }

        response = requests.get(
            url,
            headers=self.__headers,
            params=params,
            timeout=10,
        )

        if response.status_code != 200:
            return []

        return response.json()

    def start_typing(self, chat_id: str) -> None:
        url = f'{self.__api_url}/api/startTyping'
        payload = {'session': 'default', 'chatId': chat_id}
        requests.post(url, json=payload, headers=self.__headers, timeout=5)

    def stop_typing(self, chat_id: str) -> None:
        url = f'{self.__api_url}/api/stopTyping'
        payload = {'session': 'default', 'chatId': chat_id}
        requests.post(url, json=payload, headers=self.__headers, timeout=5)
