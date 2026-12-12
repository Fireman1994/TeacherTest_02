from Classes.ClassesTeacher import Teacher, DisciplineTeacher

if __name__ == '__main__':
    teacher = Teacher('Иван Петров', 'БГПУ', '4 года')

    print(teacher.get_teacher_data())
    print(teacher.add_mark('Петр Сидоров', '4'))
    print(teacher.remove_mark('Дмитрий Степанов', '3'))
    print(teacher.give_a_consultation('9Б'))
    print()


    discipline_teacher = DisciplineTeacher(
        'Иван Петров',
        'БГПУ',
        '4 года',
        'Химия',
        'Директор'
    )

    print(discipline_teacher.get_teacher_data())
    print()
    print(discipline_teacher.add_mark('Николай Иванов', '4'))
    print()
    print(discipline_teacher.remove_mark('Дмитрий Сидоров', '3'))
    print()
    print(discipline_teacher.give_a_consultation('10 Б'))