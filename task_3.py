"""Задание № 3. Полиморфизм и магические методы
1.   Перегрузите магический метод __str__ у всех классов.

У проверяющих он должен выводить информацию в следующем виде:

print(some_reviewer)
Имя: Some
Фамилия: Buddy

У лекторов:

print(some_lecturer)
Имя: Some
Фамилия: Buddy
Средняя оценка за лекции: 9.9

А у студентов так:

print(some_student)
Имя: Ruoy
Фамилия: Eman
Средняя оценка за домашние задания: 9.9
Курсы в процессе изучения: Python, Git
Завершенные курсы: Введение в программирование

2.  Реализуйте возможность сравнивать
(через операторы сравнения) между собой лекторов по средней
оценке за лекции и студентов по средней оценке за домашние задания.

"""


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
        courses_in_progress_str = ', '.join(self.courses_in_progress) \
            if self.courses_in_progress else 'Нет'
        finished_courses_str = ', '.join(self.finished_courses) \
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



some_student = Student('Ruoy', 'Eman')
some_student.courses_in_progress += ['Python', 'Git']
some_student.finished_courses += ['Введение в программирование']
some_student.grades['Python'] = [9, 10, 10, 10, 10]
some_student.grades['Git'] = [10, 10, 10, 10, 10]

some_reviewer = Reviewer('Some', 'Buddy')

some_lecturer = Lecturer('Some', 'Buddy')
some_lecturer.add_lecture_grade('Python', 9.8)
some_lecturer.add_lecture_grade('Git', 10)


print(some_reviewer)
print()
print(some_lecturer)
print()
print(some_student)


student1 = Student('Ruoy', 'Eman')
student1.grades['Python'] = [9, 10, 10, 10, 10]
student1.grades['Git'] = [10, 10, 10, 10, 10]

student2 = Student('Ольга', 'Алехина')
student2.grades['Python'] = [8, 8, 9, 9, 9]
student2.grades['Git'] = [7, 8, 8, 8, 8]

lecturer1 = Lecturer('Иван', 'Иванов')
lecturer1.add_lecture_grade('Python', 9)
lecturer1.add_lecture_grade('Git', 9.5)

lecturer2 = Lecturer('Петр', 'Петров')
lecturer2.add_lecture_grade('Python', 8)
lecturer2.add_lecture_grade('Git', 8.5)

print("Сравнение студентов:")
print(f"student1 > student2: {student1 > student2}")  # True
print(f"student1 == student2: {student1 == student2}")  # False
print(f"student1 < student2: {student1 < student2}")  # False

print("\nСравнение лекторов:")
print(f"lecturer1 > lecturer2: {lecturer1 > lecturer2}")  # True
print(f"lecturer1 == lecturer2: {lecturer1 == lecturer2}")  # False
print(f"lecturer1 < lecturer2: {lecturer1 < lecturer2}")  # False
