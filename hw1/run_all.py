"""
Скрипт для последовательного запуска всех заданий HW1
"""

import argparse
import sys
from pathlib import Path
import subprocess
from datetime import datetime
import os


def run_task(task_name, args_dict, log_file=None):
    """
    Запускает задание с заданными аргументами
    
    Args:
        task_name: имя файла задания (без .py)
        args_dict: словарь с аргументами
        log_file: путь к файлу лога (опционально)
    """
    log_msg = f"\n{'='*60}\nЗапуск {task_name}\n{'='*60}\n"
    print(log_msg)
    if log_file:
        with open(log_file, 'a', encoding='utf-8') as f:
            f.write(log_msg)
    
    task_file = Path(__file__).parent / f"{task_name}.py"
    
    cmd = [sys.executable, str(task_file)]
    
    for key, value in args_dict.items():
        cmd.append(f"--{key}")
        if value is not True:  # Для флагов без значений
            cmd.append(str(value))
    
    try:
        if log_file:
            # Запускаем с выводом и в консоль, и в файл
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
                
                def fileno(self):
                    # Возвращаем fileno первого файла (stdout) для subprocess
                    return sys.stdout.fileno()
            
            with open(log_file, 'a', encoding='utf-8') as f:
                tee = TeeOutput(sys.stdout, f)
                # Используем универсальный подход через Popen
                import subprocess as sp
                process = sp.Popen(
                    cmd,
                    stdout=sp.PIPE,
                    stderr=sp.STDOUT,
                    text=True,
                    bufsize=1
                )
                
                # Читаем вывод построчно и пишем в оба места
                for line in process.stdout:
                    print(line, end='')
                    f.write(line)
                    f.flush()
                
                result = process.wait()
                return_code = result
        else:
            result = subprocess.run(cmd, check=False)
        
        return_code = result if isinstance(result, int) else result.returncode
        if return_code != 0:
            error_msg = f"\n⚠ Задание {task_name} завершилось с ошибкой"
            print(error_msg)
            if log_file:
                with open(log_file, 'a', encoding='utf-8') as f:
                    f.write(error_msg + '\n')
        return return_code
    except Exception as e:
        error_msg = f"\n✗ Ошибка при запуске {task_name}: {e}"
        print(error_msg)
        if log_file:
            with open(log_file, 'a', encoding='utf-8') as f:
                f.write(error_msg + '\n')
        return 1


def main():
    parser = argparse.ArgumentParser(description='Запуск всех заданий HW1')
    parser.add_argument('--video_dir', type=str, required=True, 
                        help='Папка с видеофайлами')
    parser.add_argument('--use_cuda', action='store_true', 
                        help='Использовать CUDA если доступна')
    parser.add_argument('--skip_tasks', type=str, default='',
                        help='Пропустить задания (через запятую, например: 6,7)')
    parser.add_argument('--log_file', type=str, default=None,
                        help='Путь к файлу лога (если не указан, создается автоматически)')
    
    args = parser.parse_args()
    
    # Создаем папку logs если её нет
    logs_dir = Path(__file__).parent.parent / 'logs'
    logs_dir.mkdir(exist_ok=True)
    
    # Определяем файл лога
    if args.log_file:
        log_file = Path(args.log_file)
    else:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        log_file = logs_dir / f"hw1_run_{timestamp}.log"
    
    log_file.parent.mkdir(parents=True, exist_ok=True)
    
    # Инициализируем лог файл
    with open(log_file, 'w', encoding='utf-8') as f:
        f.write("="*60 + "\n")
        f.write("Лог выполнения заданий HW1\n")
        f.write(f"Дата: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("="*60 + "\n\n")
    
    print(f"Лог сохраняется в: {log_file}")
    
    # Получаем первый видеофайл для заданий, требующих один файл
    video_dir = Path(args.video_dir)
    video_files = list(video_dir.glob('*.mp4'))
    
    if len(video_files) == 0:
        error_msg = "✗ Не найдено видеофайлов в указанной папке"
        print(error_msg)
        with open(log_file, 'a', encoding='utf-8') as f:
            f.write(error_msg + '\n')
        return 1
    
    first_video = str(video_files[0])
    
    # Список пропускаемых заданий
    skip_set = set()
    if args.skip_tasks:
        skip_set = set(int(x.strip()) for x in args.skip_tasks.split(','))
    
    header = f"=== Запуск всех заданий HW1 ===\nПапка с видео: {args.video_dir}\nCUDA: {'Да' if args.use_cuda else 'Нет'}"
    if skip_set:
        header += f"\nПропускаем задания: {sorted(skip_set)}"
    header += "\n"
    
    print(header)
    with open(log_file, 'a', encoding='utf-8') as f:
        f.write(header)
    
    # Задание 1: Базовый декодер
    if 1 not in skip_set:
        run_task('task01_decoder', {
            'video': first_video,
            'num_frames': 16,
            'stride': 2
        }, log_file=str(log_file))
    
    # Задание 2: Dataset
    if 2 not in skip_set:
        run_task('task02_dataset', {
            'video_dir': args.video_dir,
            'clip_len': 16,
            'batch_size': 4,
            'num_workers': 2
        }, log_file=str(log_file))
    
    # Задание 3: Параллельная загрузка
    if 3 not in skip_set:
        run_task('task03_parallel', {
            'video_dir': args.video_dir,
            'clip_len': 16,
            'batch_size': 4,
            'num_batches': 20
        }, log_file=str(log_file))
    
    # Задание 4: Профилирование
    if 4 not in skip_set:
        task_args = {
            'video_dir': args.video_dir,
            'clip_len': 16,
            'batch_size': 4,
            'num_batches': 20
        }
        if args.use_cuda:
            task_args['use_cuda'] = True
        run_task('task04_profiling', task_args, log_file=str(log_file))
    
    # Задание 5: Prefetch
    if 5 not in skip_set:
        task_args = {
            'video_dir': args.video_dir,
            'clip_len': 16,
            'batch_size': 4,
            'num_batches': 50
        }
        if args.use_cuda:
            task_args['use_cuda'] = True
        run_task('task05_prefetch', task_args, log_file=str(log_file))
    
    # Задание 6: Pipeline overlap
    if 6 not in skip_set:
        task_args = {
            'video_dir': args.video_dir,
            'clip_len': 16,
            'num_clips': 30
        }
        if args.use_cuda:
            task_args['use_cuda'] = True
        run_task('task06_pipeline_overlap', task_args, log_file=str(log_file))
    
    # Задание 7: Аппаратное декодирование
    if 7 not in skip_set:
        run_task('task07_hardware_decode', {
            'video_dir': args.video_dir,
            'clip_len': 16,
            'num_runs': 20
        }, log_file=str(log_file))
    
    # Задание 8: GPU препроцессинг
    if 8 not in skip_set:
        task_args = {
            'video_dir': args.video_dir,
            'clip_len': 16,
            'batch_size': 4,
            'num_batches': 20
        }
        if args.use_cuda:
            task_args['use_cuda'] = True
        run_task('task08_gpu_preprocess', task_args, log_file=str(log_file))
    
    # Задание 9: Стабильность FPS
    if 9 not in skip_set:
        task_args = {
            'video_dir': args.video_dir,
            'clip_len': 16,
            'num_iterations': 100
        }
        if args.use_cuda:
            task_args['use_cuda'] = True
        run_task('task09_fps_stability', task_args, log_file=str(log_file))
    
    # Задание 10: Real-time пайплайн
    if 10 not in skip_set:
        task_args = {
            'video': first_video,
            'clip_len': 16,
            'duration': 10
        }
        if args.use_cuda:
            task_args['use_cuda'] = True
        run_task('task10_realtime_pipeline', task_args, log_file=str(log_file))
    
    footer = "\n" + "="*60 + "\nВсе задания завершены!\n" + "="*60 + "\n\nРезультаты сохранены в папке outputs/hw1/\n"
    footer += f"Лог сохранен в: {log_file}\n"
    
    print(footer)
    with open(log_file, 'a', encoding='utf-8') as f:
        f.write(footer)
    
    return 0


if __name__ == "__main__":
    exit(main())

