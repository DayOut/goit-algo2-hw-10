class Teacher:
    def __init__(
        self,
        first_name: str,
        last_name: str,
        age: int,
        email: str,
        can_teach_subjects: set[str],
    ):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.can_teach_subjects = set(can_teach_subjects)
        self.assigned_subjects: set[str] = set()

    def __repr__(self):
        return f"{self.first_name} {self.last_name} ({self.age})"


def create_schedule(subjects: set[str], teachers: list[Teacher]) -> list[Teacher] | None:
    assigned_teachers: list[Teacher] = []
    uncovered_subjects = set(subjects)
    available_teachers = teachers.copy()

    while uncovered_subjects:
        candidates = [
            teacher for teacher in available_teachers if teacher.can_teach_subjects & uncovered_subjects
        ]
        if not candidates:
            return None
        # Вибрати викладача, який покриває найбільше предметів, молодших — у разі рівності
        best_teacher = max(
            candidates,
            key=lambda t: (len(t.can_teach_subjects & uncovered_subjects), -t.age)
        )
        assigned = best_teacher.can_teach_subjects & uncovered_subjects
        best_teacher.assigned_subjects = assigned
        uncovered_subjects -= assigned
        assigned_teachers.append(best_teacher)
        available_teachers.remove(best_teacher)
    return assigned_teachers


if __name__ == '__main__':
    subjects = {'Математика', 'Фізика', 'Хімія', 'Інформатика', 'Біологія'}
    teachers = [
        Teacher("Олександр", "Іваненко", 45, "o.ivanenko@example.com", {'Математика', 'Фізика'}),
        Teacher("Марія", "Петренко", 38, "m.petrenko@example.com", {'Хімія'}),
        Teacher("Сергій", "Коваленко", 50, "s.kovalenko@example.com", {'Інформатика', 'Математика'}),
        Teacher("Наталія", "Шевченко", 29, "n.shevchenko@example.com", {'Біологія', 'Хімія'}),
        Teacher("Дмитро", "Бондаренко", 35, "d.bondarenko@example.com", {'Фізика', 'Інформатика'}),
        Teacher("Олена", "Гриценко", 42, "o.grytsenko@example.com", {'Біологія'}),
    ]

    schedule = create_schedule(subjects, teachers)

    if schedule:
        print("Розклад занять:")
        for teacher in schedule:
            print(f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}")
            print(f"   Викладає предмети: {', '.join(sorted(teacher.assigned_subjects))}\n")
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")