notes = []

def add_note():
    text = input("Введите заметку: ")
    notes.append(text)

def show_notes():
    print("\nСписок заметок:")
    for i, note in enumerate(notes, 1):
        print(f"{i}. {note}")

def delete_note():
    show_notes()
    num = int(input("Введите номер заметки для удаления: "))
    if 1 <= num <= len(notes):
        notes.pop(num - 1)
        print("Заметка удалена!")
    else:
        print("Неверный номер")

while True:
    print("\n1 - Добавить заметку")
    print("2 - Показать заметки")
    print("3 - Удалить заметку")
    print("0 - Выход")

    choice = input("Выберите действие: ")

    if choice == "1":
        add_note()
    elif choice == "2":
        show_notes()
    elif choice == "3":
        delete_note()
    elif choice == "0":
        break