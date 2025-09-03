# elixir_analyzer.py
import os
import glob
import json
from pathlib import Path
from deepseek_integration import deepseek  # Ваш модуль для API

class ElixirProjectAnalyzer:
    def __init__(self, max_files=15, max_file_size=5000):
        self.max_files = max_files
        self.max_file_size = max_file_size
        self.elixir_extensions = ['.ex', '.exs', '.heex', '.leex', '.eex']
    
    def is_elixir_file(self, filename):
        return any(filename.endswith(ext) for ext in self.elixir_extensions)
    
    def get_elixir_project_structure(self):
        """Получает структуру Elixir проекта"""
        elixir_files = []
        
        for root, dirs, files in os.walk('.'):
            # Игнорируем стандартные папки
            if any(ignore in root for ignore in [
                '_build', 'deps', 'node_modules', '.git', 
                'cover', 'doc', 'priv/static'
            ]):
                continue
            
            for file in files:
                if self.is_elixir_file(file):
                    full_path = os.path.join(root, file)
                    elixir_files.append(full_path)
        
        return elixir_files[:self.max_files]
    
    def read_elixir_file(self, filepath):
        """Читает Elixir файл с обработкой ошибок"""
        try:
            if os.path.getsize(filepath) > self.max_file_size:
                return f"# Файл слишком большой: {filepath}"
            
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
                return f"# Файл: {filepath}\n{content}"
                
        except Exception as e:
            return f"# Ошибка чтения {filepath}: {str(e)}"
    
    def get_mix_exs(self):
        """Получает содержимое mix.exs"""
        try:
            with open('mix.exs', 'r', encoding='utf-8') as f:
                return f.read()
        except:
            return "mix.exs не найден"
    
    def get_config_files(self):
        """Получает конфигурационные файлы"""
        config_files = []
        for config_file in ['config/config.exs', 'config/dev.exs', 'config/prod.exs', 'config/test.exs']:
            if os.path.exists(config_file):
                with open(config_file, 'r', encoding='utf-8') as f:
                    config_files.append(f"# {config_file}\n{f.read()}")
        return "\n\n".join(config_files)
    
    def create_elixir_context(self):
        """Создает контекст для анализа Elixir проекта"""
        print("📁 Анализирую структуру Elixir проекта...")
        
        context_parts = []
        
        # 1. mix.exs
        mix_content = self.get_mix_exs()
        context_parts.append(f"# mix.exs\n{mix_content}")
        
        # 2. Конфигурационные файлы
        config_content = self.get_config_files()
        if config_content:
            context_parts.append(f"# Конфигурационные файлы\n{config_content}")
        
        # 3. Основные файлы проекта
        elixir_files = self.get_elixir_project_structure()
        context_parts.append(f"# Структура проекта ({len(elixir_files)} файлов)")
        
        for filepath in elixir_files:
            content = self.read_elixir_file(filepath)
            context_parts.append(content)
        
        return "\n\n" + "\n\n".join(context_parts) + "\n\n"
