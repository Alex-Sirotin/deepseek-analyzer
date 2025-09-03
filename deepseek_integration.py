# deepseek_integration.py
import os
import requests
from dotenv import load_dotenv
import json

# Загружаем переменные окружения
load_dotenv()

class DeepSeekVSCode:
    def __init__(self):
        self.api_key = os.getenv('DEEPSEEK_API_KEY')
        self.api_url = os.getenv('DEEPSEEK_API_URL')
        
    def ask_deepseek(self, prompt, context=None):
        """Отправляет запрос к DeepSeek API"""
        if not self.api_key:
            return "Ошибка: API ключ не найден. Проверьте .env файл"
        
        messages = [{"role": "user", "content": prompt}]
        
        if context:
            messages.insert(0, {"role": "system", "content": context})
        
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            data = {
                "model": "deepseek-coder",
                "messages": messages,
                "temperature": 0.7,
                "max_tokens": 2000
            }
            
            response = requests.post(self.api_url, headers=headers, json=data, timeout=30)
            response.raise_for_status()
            
            result = response.json()
            return result['choices'][0]['message']['content']
            
        except Exception as e:
            return f"Ошибка: {str(e)}"

# Создаем глобальный экземпляр
deepseek = DeepSeekVSCode()
