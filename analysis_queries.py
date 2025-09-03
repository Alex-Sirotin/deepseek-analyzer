# elixir_analysis_queries.py
from elixir_analyzer import ElixirProjectAnalyzer
from deepseek_integration import deepseek

def analyze_elixir_architecture():
    """Анализ архитектуры Elixir проекта"""
    analyzer = ElixirProjectAnalyzer()
    context = analyzer.create_elixir_context()
    
    prompt = """Ты опытный Elixir разработчик. Проанализируй этот Elixir/Phoenix проект:

1. **Архитектура**: 
   - Соответствует ли проект принципам Hexagonal Architecture?
   - Как организованы контексты (Contexts)?
   - Есть ли разделение на слои?

2. **Качество кода**:
   - Соответствие Elixir best practices
   - Использование pipe operator |>
   - Правильное использование pattern matching

3. **Производительность**:
   - Потенциальные bottlenecks
   - Оптимизация ETS/processes
   - N+1 queries в Ecto

4. **Безопасность**:
   - Валидация данных
   - SQL injection prevention
   - Phoenix security practices

Дай конкретные рекомендации для улучшения."""
    
    return deepseek.ask_deepseek(prompt, context=context)

def analyze_phoenix_project():
    """Специфический анализ Phoenix фреймворка"""
    analyzer = ElixirProjectAnalyzer()
    context = analyzer.create_elixir_context()
    
    prompt = """Анализируй как Senior Phoenix разработчик:

1. **Phoenix Structure**:
   - Правильность организации endpoints
   - Использование Phoenix LiveView если есть
   - Webpack vs esbuild конфигурация

2. **Ecto Models**:
   - Миграции и схемы
   - Associations и preloading
   - Query optimization

3. **Testing**:
   - ExUnit тесты
   - Async тесты
   - Mocks и fixtures

4. **Deployment**:
   - Docker конфигурация
   - Release configuration
   - Environment variables

Предложи improvements specific для Phoenix."""
    
    return deepseek.ask_deepseek(prompt, context=context)
