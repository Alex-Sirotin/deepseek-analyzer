# elixir_utils.py
import subprocess
import questionary

def get_elixir_version():
    """Получает версию Elixir"""
    try:
        result = subprocess.run(['elixir', '--version'], 
                              capture_output=True, text=True)
        return result.stdout
    except:
        return "Elixir не установлен"

def get_mix_dependencies():
    """Получает зависимости проекта"""
    try:
        result = subprocess.run(['mix', 'deps'], 
                              capture_output=True, text=True)
        return result.stdout
    except:
        return "Не удалось получить зависимости"

def interactive_elixir_analysis():
    """Интерактивный анализ Elixir проекта"""
    print(f"🟣 Elixir Version: {get_elixir_version()}")
    
    analysis_type = questionary.select(
        "Выберите тип анализа Elixir проекта:",
        choices=[
            "Архитектура и структура",
            "Анализ кода и best practices",
            "Поиск антипаттернов и проблем",
            "Генерация документации",
            "Анализ производительности"
        ]
    ).ask()
    
    # Запуск соответствующего анализа
    if analysis_type == "Архитектура и структура":
        return analyze_elixir_architecture()
    elif analysis_type == "Анализ кода и best practices":
        return analyze_phoenix_project()
    # ... и т.д.
