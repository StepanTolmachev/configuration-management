import tkinter as tk
from tkinter import scrolledtext, Entry
import os
import re


class VFSEmulator:
    def __init__(self, root):
        self.root = root
        self.root.title("VFS - Virtual File System Emulator")
        self.current_directory = os.getcwd()
        self.setup_ui()

    def setup_ui(self):
        """Настройка пользовательского интерфейса"""
        # Основной текстовый виджет для вывода
        self.output_area = scrolledtext.ScrolledText(
            self.root,
            wrap=tk.WORD,
            width=80,
            height=25,
            bg='black',
            fg='white',
            insertbackground='white'
        )
        self.output_area.pack(padx=10, pady=10)
        self.output_area.config(state=tk.DISABLED)

        # Поле ввода команд
        input_frame = tk.Frame(self.root)
        input_frame.pack(padx=10, pady=5, fill=tk.X)

        self.prompt_label = tk.Label(
            input_frame,
            text=f"{self.current_directory}$ ",
            bg='black',
            fg='green',
            font=('Courier', 10)
        )
        self.prompt_label.pack(side=tk.LEFT)

        self.command_entry = Entry(
            input_frame,
            bg='black',
            fg='white',
            insertbackground='white',
            font=('Courier', 10)
        )
        self.command_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.command_entry.bind('<Return>', self.execute_command)
        self.command_entry.focus()

        # Приветственное сообщение
        self.print_output("Добро пожаловать в VFS эмулятор!\n")
        self.print_output("Доступные команды: ls, cd, exit\n")
        self.print_output("Для выхода введите 'exit'\n\n")

    def parse_command(self, command_line):
        """Парсер команд с поддержкой переменных окружения"""
        if not command_line.strip():
            return "", []

        # Раскрываем переменные окружения
        def expand_env_vars(match):
            var_name = match.group(1)
            return os.getenv(var_name, '')

        # Заменяем $VARIABLE на значения из окружения
        expanded_line = re.sub(r'\$([A-Za-z_][A-Za-z0-9_]*)', expand_env_vars, command_line)

        # Разбиваем на команду и аргументы
        parts = expanded_line.split()
        if not parts:
            return "", []

        command = parts[0]
        args = parts[1:] if len(parts) > 1 else []

        return command, args

    def execute_command(self, event):
        """Обработчик выполнения команд"""
        command_line = self.command_entry.get().strip()
        self.command_entry.delete(0, tk.END)

        # Выводим введенную команду
        self.print_output(f"{self.current_directory}$ {command_line}\n")

        if not command_line:
            return

        command, args = self.parse_command(command_line)

        if not command:
            return

        # Обработка команд
        if command == "exit":
            self.exit_shell()
        elif command == "ls":
            self.cmd_ls(args)
        elif command == "cd":
            self.cmd_cd(args)
        else:
            self.print_output(f"Команда '{command}' не найдена\n")

    def cmd_ls(self, args):
        """Команда ls - заглушка"""
        self.print_output(f"ls: аргументы {args}\n")
        self.print_output("file1.txt  file2.txt  directory1/\n")

    def cmd_cd(self, args):
        """Команда cd - заглушка"""
        if not args:
            # cd без аргументов - переход в домашнюю директорию
            new_dir = os.getenv('HOME', '/')
            self.print_output(f"cd: переход в домашнюю директорию {new_dir}\n")
            self.current_directory = new_dir
        else:
            target_dir = args[0]
            self.print_output(f"cd: попытка перехода в {target_dir}\n")

            if target_dir == "..":
                # Имитация перехода на уровень выше
                self.current_directory = os.path.dirname(self.current_directory) or "/"
                self.print_output(f"Переход в родительскую директорию: {self.current_directory}\n")
            else:
                # Имитация перехода в указанную директорию
                if target_dir.startswith('/'):
                    self.current_directory = target_dir
                else:
                    self.current_directory = os.path.join(self.current_directory, target_dir)
                self.print_output(f"Текущая директория: {self.current_directory}\n")

        # Обновляем prompt
        self.prompt_label.config(text=f"{self.current_directory}$ ")

    def exit_shell(self):
        """Команда exit"""
        self.print_output("Завершение работы VFS эмулятора...\n")
        self.root.quit()

    def print_output(self, text):
        """Вывод текста в область вывода"""
        self.output_area.config(state=tk.NORMAL)
        self.output_area.insert(tk.END, text)
        self.output_area.see(tk.END)
        self.output_area.config(state=tk.DISABLED)


def main():
    root = tk.Tk()
    app = VFSEmulator(root)
    root.mainloop()


if __name__ == "__main__":
    main()