notes = []

def add_note():
    text = input("Введите заметку: ")
    notes.append(text)

def show_notes():
    print("\nСписок заметок:")
    for i, note in enumerate(notes, 1):
        print(f"{i}. {note}")

def save_notes():
    with open("notes.txt", "w", encoding="utf-8") as f:
        for note in notes:
            f.write(note + "\n")
    print("Заметки сохранены в notes.txt")

while True:
    print("\n1 - Добавить заметку")
    print("2 - Показать заметки")
    print("3 - Сохранить в файл")
    print("0 - Выход")

    choice = input("Выберите действие: ")

    if choice == "1":
        add_note()
    elif choice == "2":
        show_notes()
    elif choice == "3":
        save_notes()
    elif choice == "0":
        break