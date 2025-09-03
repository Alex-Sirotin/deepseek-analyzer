# elixir_code_generation.py
from elixir_analyzer import ElixirProjectAnalyzer
from deepseek_integration import deepseek

def generate_elixir_context_module():
    """Генерация контекстного модуля"""
    analyzer = ElixirProjectAnalyzer()
    context = analyzer.create_elixir_context()
    
    prompt = """На основе анализа проекта, сгенерируй недостающий контекстный модуль.
Верни только чистый Elixir код без объяснений.

Требования:
- Используй Ecto и Phoenix best practices
- Добавь типы (typespecs)
- Реализуй базовые CRUD операции
- Добавь валидации
- Используй pattern matching"""
    
    return deepseek.ask_deepseek(prompt, context=context)

def generate_ecto_migration():
    """Генерация миграции Ecto"""
    analyzer = ElixirProjectAnalyzer()
    context = analyzer.create_elixir_context()
    
    prompt = """Сгенерируй Ecto миграцию на основе структуры проекта.
Верни только код миграции без объяснений.

Включи:
- create table/alter table
- indexes
- foreign keys
- timestamps"""
    
    return deepseek.ask_deepseek(prompt, context=context)