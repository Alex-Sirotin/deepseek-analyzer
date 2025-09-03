# elixir_problem_detector.py
from elixir_analyzer import ElixirProjectAnalyzer
from deepseek_integration import deepseek

def find_elixir_anti_patterns():
    """Поиск антипаттернов в Elixir"""
    analyzer = ElixirProjectAnalyzer()
    context = analyzer.create_elixir_context()
    
    prompt = """Найди Elixir антипаттерны и проблемы:

1. **Process leaks** - неправильное использование GenServer/Agent
2. **Memory leaks** - large binary handling
3. **Blocking operations** - в main process
4. **Poor Ecto usage** - N+1, unnecessary preloading
5. **Pattern matching issues** - слишком сложные matches
6. **Testing problems** - медленные или flaky тесты

Укажи конкретные файлы и строки с проблемами."""
    
    return deepseek.ask_deepseek(prompt, context=context)

def check_otp_compliance():
    """Проверка OTP compliance"""
    analyzer = ElixirProjectAnalyzer()
    context = analyzer.create_elixir_context()
    
    prompt = """Проверь соответствие OTP принципам:

1. **Supervision trees** - правильная структура
2. **GenServer design** - state management
3. **Application structure** - правильный startup
4. **Fault tolerance** - error handling
5. **Hot code reload** - возможности

Дай рекомендации по улучшению."""
    
    return deepseek.ask_deepseek(prompt, context=context)
