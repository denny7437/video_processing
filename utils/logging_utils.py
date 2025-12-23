"""
Утилиты для логирования выполнения заданий
"""

import sys
from pathlib import Path
from datetime import datetime
from contextlib import contextmanager


def setup_logging(log_file=None, task_name=None):
    """
    Настраивает логирование для задания
    
    Args:
        log_file: путь к файлу лога (если None, создается автоматически)
        task_name: имя задания для автоматического создания имени файла
        
    Returns:
        путь к файлу лога
    """
    logs_dir = Path(__file__).parent.parent / 'logs'
    logs_dir.mkdir(exist_ok=True)
    
    if log_file is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        if task_name:
            log_file = logs_dir / f"{task_name}_{timestamp}.log"
        else:
            log_file = logs_dir / f"run_{timestamp}.log"
    else:
        log_file = Path(log_file)
        log_file.parent.mkdir(parents=True, exist_ok=True)
    
    return log_file


@contextmanager
def log_to_file(log_file, mode='a'):
    """
    Контекстный менеджер для перенаправления stdout и stderr в файл
    
    Usage:
        with log_to_file('log.txt'):
            print("Это будет записано в файл")
    """
    log_path = Path(log_file)
    log_path.parent.mkdir(parents=True, exist_ok=True)
    
    original_stdout = sys.stdout
    original_stderr = sys.stderr
    
    try:
        with open(log_path, mode, encoding='utf-8') as f:
            class TeeOutput:
                def __init__(self, *files):
                    self.files = files
                
                def write(self, obj):
                    for f in self.files:
                        f.write(obj)
                        f.flush()
                
                def flush(self):
                    for f in self.files:
                        f.flush()
            
            tee = TeeOutput(original_stdout, f)
            sys.stdout = tee
            sys.stderr = tee
            
            yield
            
    finally:
        sys.stdout = original_stdout
        sys.stderr = original_stderr


def write_log_header(log_file, task_name, **kwargs):
    """
    Записывает заголовок в лог файл
    
    Args:
        log_file: путь к файлу лога
        task_name: имя задания
        **kwargs: дополнительные параметры для записи
    """
    log_path = Path(log_file)
    log_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(log_path, 'a', encoding='utf-8') as f:
        f.write("="*60 + "\n")
        f.write(f"Задание: {task_name}\n")
        f.write(f"Дата: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        if kwargs:
            for key, value in kwargs.items():
                f.write(f"{key}: {value}\n")
        f.write("="*60 + "\n\n")

