# 1. Создаем виртуальное окружение
python -m venv deepseek-env

# 2. Активируем
source deepseek-env/bin/activate

# 3. Устанавливаем пакеты
pip install requests python-dotenv questionary

# 4. Создаем .env файл с API ключом
echo "DEEPSEEK_API_KEY=your_actual_api_key_here" > .env

# 5. Запускаем анализатор
python elixir_analyzer.py

# 6. Когда закончите, деактивируйте
deactivate
