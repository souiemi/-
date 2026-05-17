import json
import os

# Имя файла, в котором будут сохраняться задачи
FILE_NAME = "tasks.json"

def load_tasks():
    """Загружает задачи из файла, если он существует."""
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, 'r', encoding='utf-8') as file:
            return json.load(file)
    return []

def save_tasks(tasks):
    """Сохраняет список задач в файл."""
    with open(FILE_NAME, 'w', encoding='utf-8') as file:
        json.dump(tasks, file, ensure_ascii=False, indent=4)

def main():
    tasks = load_tasks()
    
    while True:
        print("\n--- Менеджер задач ---")
        print("1. Посмотреть список задач")
        print("2. Добавить задачу")
        print("3. Удалить задачу")
        print("4. Выйти")
        
        choice = input("Выберите действие (1-4): ")
        
        if choice == '1':
            if not tasks:
                print("\n[!] Ваш список задач пуст.")
            else:
                print("\nВаши задачи:")
                for index, task in enumerate(tasks, 1):
                    print(f"{index}. {task}")
                    
        elif choice == '2':
            new_task = input("\nВведите новую задачу: ")
            tasks.append(new_task)
            save_tasks(tasks)
            print("[+] Задача успешно добавлена!")
            
        elif choice == '3':
            try:
                task_num = int(input("\nВведите номер задачи для удаления: "))
                if 1 <= task_num <= len(tasks):
                    removed_task = tasks.pop(task_num - 1)
                    save_tasks(tasks)
                    print(f"[-] Задача '{removed_task}' удалена!")
                else:
                    print("[!] Задачи с таким номером нет.")
            except ValueError:
                print("[!] Пожалуйста, введите корректное число.")
                
        elif choice == '4':
            print("\nВыход из программы. Продуктивного дня!")
            break
            
        else:
            print("\n[!] Неверная команда, попробуйте еще раз.")

if __name__ == "__main__":
    main()