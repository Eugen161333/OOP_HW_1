"""Задание № 4. Полевые испытания

Создайте по 2 экземпляра каждого класса, вызовите все созданные
 методы, а также реализуйте две функции:

1. для подсчета средней оценки за домашние задания по всем
студентам в рамках конкретного курса (в качестве аргументов 
принимаем список студентов и название курса);
2. для подсчета средней оценки за лекции всех лекторов в рамках курса
(в качестве аргумента принимаем список лекторов и название курса)."""


class Student:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}


    def get_average_hw_grade(self):
        total_grades = 0
        count = 0
        for grades_list in self.grades.values():
            total_grades += sum(grades_list)
            count += len(grades_list)
        return total_grades / count if count > 0 else 0


    def __str__(self):
        courses_in_progress_str = ', '.join(self.courses_in_progress)\
            if self.courses_in_progress else 'Нет'
        finished_courses_str = ', '.join(self.finished_courses)\
            if self.finished_courses else 'Нет'
        average_grade = round(self.get_average_hw_grade(), 1)

        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {average_grade}\n"
                f"Курсы в процессе изучения: {courses_in_progress_str}\n"
                f"Завершенные курсы: {finished_courses_str}")


    def __lt__(self, other):
        if isinstance(other, Student):
            return self.get_average_hw_grade() < other.get_average_hw_grade()
        return NotImplemented


    def __le__(self, other):
        if isinstance(other, Student):
            return self.get_average_hw_grade() <= other.get_average_hw_grade()
        return NotImplemented


    def __eq__(self, other):
        if isinstance(other, Student):
            return self.get_average_hw_grade() == other.get_average_hw_grade()
        return NotImplemented


    def __ne__(self, other):
        if isinstance(other, Student):
            return self.get_average_hw_grade() != other.get_average_hw_grade()
        return NotImplemented


    def __gt__(self, other):
        if isinstance(other, Student):
            return self.get_average_hw_grade() > other.get_average_hw_grade()
        return NotImplemented


    def __ge__(self, other):
        if isinstance(other, Student):
            return self.get_average_hw_grade() >= other.get_average_hw_grade()
        return NotImplemented



class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


    def rate_hw(self, student, course, grade):
        if (isinstance(student, Student) and course in self.courses_attached
                and course in student.courses_in_progress):
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'



class Reviewer(Mentor):
    def __str__(self):
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}")



class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.lecture_grades = {}


    def add_lecture_grade(self, course, grade):
        if course in self.lecture_grades:
            self.lecture_grades[course].append(grade)
        else:
            self.lecture_grades[course] = [grade]


    def get_average_lecture_grade(self):
        total_grades = 0
        count = 0
        for grades_list in self.lecture_grades.values():
            total_grades += sum(grades_list)
            count += len(grades_list)
        return total_grades / count if count > 0 else 0


    def __str__(self):
        average_grade = round(self.get_average_lecture_grade(), 1)
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за лекции: {average_grade}")


    def __lt__(self, other):
        if isinstance(other, Lecturer):
            return self.get_average_lecture_grade() < other.get_average_lecture_grade()
        return NotImplemented


    def __le__(self, other):
        if isinstance(other, Lecturer):
            return self.get_average_lecture_grade() <= other.get_average_lecture_grade()
        return NotImplemented


    def __eq__(self, other):
        if isinstance(other, Lecturer):
            return self.get_average_lecture_grade() == other.get_average_lecture_grade()
        return NotImplemented


    def __ne__(self, other):
        if isinstance(other, Lecturer):
            return self.get_average_lecture_grade() != other.get_average_lecture_grade()
        return NotImplemented


    def __gt__(self, other):
        if isinstance(other, Lecturer):
            return self.get_average_lecture_grade() > other.get_average_lecture_grade()
        return NotImplemented


    def __ge__(self, other):
        if isinstance(other, Lecturer):
            return self.get_average_lecture_grade() >= other.get_average_lecture_grade()
        return NotImplemented


def get_average_student_grade_by_course(students, course):
    total_grades = 0
    total_count = 0

    for student in students:
        if course in student.grades:
            grades = student.grades[course]
            total_grades += sum(grades)
            total_count += len(grades)

    return total_grades / total_count if total_count > 0 else 0


def get_average_lecturer_grade_by_course(lecturers, course):
    total_grades = 0
    total_count = 0

    for lecturer in lecturers:
        if course in lecturer.lecture_grades:
            grades = lecturer.lecture_grades[course]
            total_grades += sum(grades)
            total_count += len(grades)

    return total_grades / total_count if total_count > 0 else 0


student1 = Student('Ruoy', 'Eman')
student2 = Student('Ольга', 'Алехина')

reviewer1 = Reviewer('Some', 'Buddy')
reviewer2 = Reviewer('Василий', 'Васильев')

lecturer1 = Lecturer('Иван', 'Иванов')
lecturer2 = Lecturer('Петр', 'Петров')

student1.courses_in_progress += ['Python', 'Git']
student1.finished_courses += ['Введение в программирование']
student1.grades['Python'] = [9, 10, 10]
student1.grades['Git'] = [9, 9]

student2.courses_in_progress += ['Python', 'Math']
student2.finished_courses += ['Основы алгоритмов']
student2.grades['Python'] = [8, 8, 9]
student2.grades['Math'] = [7, 8]

reviewer1.courses_attached += ['Python', 'Git']
reviewer2.courses_attached += ['Math', 'Python']

lecturer1.courses_attached += ['Python', 'Math']
lecturer2.courses_attached += ['Git', 'Python']

lecturer1.add_lecture_grade('Python', 9)
lecturer1.add_lecture_grade('Python', 10)
lecturer1.add_lecture_grade('Math', 8.5)

lecturer2.add_lecture_grade('Git', 9.5)
lecturer2.add_lecture_grade('Python', 8)
lecturer2.add_lecture_grade('Python', 9)

reviewer1.rate_hw(student1, 'Python', 10)
reviewer1.rate_hw(student1, 'Git', 9)
reviewer1.rate_hw(student2, 'Python', 8)

reviewer2.rate_hw(student2, 'Math', 9)
reviewer2.rate_hw(student1, 'Python', 9)

reviewer2.rate_hw(student2, 'Python', 7)


print(reviewer1)
print()
print(reviewer2)
print()
print(lecturer1)
print()
print(lecturer2)
print()
print(student1)
print()
print(student2)
print()


print(f"student1 > student2: {student1 > student2}")
print(f"student1 == student2: {student1 == student2}")
print(f"student1 < student2: {student1 < student2}")
print()

print(f"lecturer1 > lecturer2: {lecturer1 > lecturer2}")
print(f"lecturer1 == lecturer2: {lecturer1 == lecturer2}")
print(f"lecturer1 < lecturer2: {lecturer1 < lecturer2}")
print()


students_list = [student1, student2]
lecturers_list = [lecturer1, lecturer2]

avg_student_python = get_average_student_grade_by_course(students_list, 'Python')
print(f"Средняя оценка студентов по курсу Python: {avg_student_python:.1f}")

avg_student_git = get_average_student_grade_by_course(students_list, 'Git')
print(f"Средняя оценка студентов по курсу Git: {avg_student_git:.1f}")

avg_student_math = get_average_student_grade_by_course(students_list, 'Math')
print(f"Средняя оценка студентов по курсу Math: {avg_student_math:.1f}")
print()

avg_lecturer_python = get_average_lecturer_grade_by_course(lecturers_list, 'Python')
print(f"Средняя оценка лекторов по курсу Python: {avg_lecturer_python:.1f}")

avg_lecturer_git = get_average_lecturer_grade_by_course(lecturers_list, 'Git')
print(f"Средняя оценка лекторов по курсу Git: {avg_lecturer_git:.1f}")

avg_lecturer_math = get_average_lecturer_grade_by_course(lecturers_list, 'Math')
print(f"Средняя оценка лекторов по курсу Math: {avg_lecturer_math:.1f}")
