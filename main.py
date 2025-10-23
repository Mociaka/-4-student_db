from student import Student
from student_data import StudentData
from database import Database

def main():
    db = Database()

    # --- Створення студента ---
    s1 = Student("Іваненко Іван Іванович", "ПЗ-22", "2004-05-14", "Київ")

    # --- Реальні та бажані оцінки ---

    real_grades = [80, 90, 70]
    desired_grades = [95, 100, 90]

    student_data = StudentData(s1, real_grades, desired_grades)

    # --- Додавання в базу ---
    db.insert_student(student_data.to_dict())

    # --- Виведення даних ---
    print("Список студентів у базі:")
    for row in db.fetch_all():
        print(row)

    # --- Оновлення ---
    db.update_student("Іваненко Іван Іванович", "ПЗ-23")

    # --- Видалення ---
    # db.delete_student("Іваненко Іван Іванович")

if __name__ == "__main__":
    main()
