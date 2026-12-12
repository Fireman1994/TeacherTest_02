class Teacher:
    def __init__(self, name, education, experience):
        self.__name = name
        self.__education = education
        self._experience = experience

    @property
    def name(self):
        return self.__name

    @property
    def education(self):
        return self.__education

    @property
    def experience(self):
        return self._experience

    @experience.setter
    def experience(self, years):
        self._experience = years

    def get_teacher_data(self):
        return f'{self.name}, образование {self.education}, опыт работы {self.experience}'

    def add_mark(self, name_student, mark):
        return f'{self.name} поставил оценку {mark} студенту {name_student}'

    def remove_mark(self, name_student, mark):
        return f'{self.name} удалил оценку {mark} студенту {name_student}'

    def give_a_consultation(self, klass):
        return f'{self.name} провел консультацию в классе {klass}'


class DisciplineTeacher(Teacher):
    def __init__(self, name, education, experience, discipline, job_title):
        super().__init__(name, education, experience)
        self.__discipline = discipline
        self.__job_title = job_title

    @property
    def discipline(self):
        return self.__discipline

    @property
    def job_title(self):
        return self.__job_title

    @job_title.setter
    def job_title(self, title):
        self.__job_title = title

    def get_teacher_data(self):
        return (f'{self.name}, образование {self.education}, опыт работы {self.experience}.\n'
                f'Предмет {self.discipline}, должность {self.job_title}')

    def add_mark(self, name_student, mark):
        return f'{self.name} поставил оценку {mark} студенту {name_student}.\nПредмет {self.discipline}'

    def remove_mark(self, name_student, mark):
        return f'{self.name} удалил оценку {mark} студенту {name_student}.\nПредмет {self.discipline}'

    def give_a_consultation(self, klass):
        return (f'{self.name} провел консультацию в классе {klass}.\n'
                f'По предмету {self.discipline} как {self.job_title}')