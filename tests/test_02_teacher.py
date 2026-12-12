import unittest
from Classes.ClassesTeacher import Teacher, DisciplineTeacher


class TestTeacher(unittest.TestCase):
    def setUp(self):
        self.teacher = Teacher("Иван Петров", "БГПУ", 4)

    def test_01(self):
        self.assertEqual(self.teacher.name, "Иван Петров")
        self.assertEqual(self.teacher.education, "БГПУ")
        self.assertEqual(self.teacher.experience, 4)

    def test_02(self):
        self.teacher.experience = 5
        self.assertEqual(self.teacher.experience, 5)

    def test_03(self):
        self.assertEqual(
            self.teacher.get_teacher_data(),
            "Иван Петров, образование БГПУ, опыт работы 4"
        )

    def test_04(self):
        self.assertEqual(
            self.teacher.add_mark("Петр Сидоров", 4),
            "Иван Петров поставил оценку 4 студенту Петр Сидоров"
        )

    def test_05(self):
        self.assertEqual(
            self.teacher.remove_mark("Дмитрий Степанов", 3),
            "Иван Петров удалил оценку 3 студенту Дмитрий Степанов"
        )

    def test_06(self):
        self.assertEqual(
            self.teacher.give_a_consultation("9Б"),
            "Иван Петров провел консультацию в классе 9Б"
        )


class TestDisciplineTeacher(unittest.TestCase):
    def setUp(self):
        self.d_teacher = DisciplineTeacher(
            "Иван Петров", "БГПУ", 4, "Химия", "Директор"
        )

    def test_07(self):
        self.assertEqual(self.d_teacher.name, "Иван Петров")
        self.assertEqual(self.d_teacher.education, "БГПУ")
        self.assertEqual(self.d_teacher.experience, 4)
        self.assertEqual(self.d_teacher.discipline, "Химия")
        self.assertEqual(self.d_teacher.job_title, "Директор")

    def test_08(self):
        self.d_teacher.job_title = "Завуч"
        self.assertEqual(self.d_teacher.job_title, "Завуч")

    def test_09(self):
        self.assertEqual(
            self.d_teacher.get_teacher_data(),
            "Иван Петров, образование БГПУ, опыт работы 4.\n"
            "Предмет Химия, должность Директор"
        )

    def test_10(self):
        self.assertEqual(
            self.d_teacher.add_mark("Петр Сидоров", 4),
            "Иван Петров поставил оценку 4 студенту Петр Сидоров.\n"
            "Предмет Химия"
        )

    def test_11(self):
        self.assertEqual(
            self.d_teacher.remove_mark("Дмитрий Степанов", 3),
            "Иван Петров удалил оценку 3 студенту Дмитрий Степанов.\n"
            "Предмет Химия"
        )

    def test_12(self):
        self.assertEqual(
            self.d_teacher.give_a_consultation("9Б"),
            "Иван Петров провел консультацию в классе 9Б.\n"
            "По предмету Химия как Директор"
        )
