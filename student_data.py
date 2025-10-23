from performance import Performance, DesiredPerformance

class StudentData:
    def __init__(self, student, real_grades, desired_grades):
        self.student = student
        self.real_performance = PerformanceImpl( real_grades)
        self.desired_performance = DesiredPerformance( desired_grades)

    def to_dict(self):
        return {
            "pib": self.student.get_pib(),
            "group_number": self.student.get_group_number(),
            "birth_date": self.student.get_birth_date(),
            "average_real": self.real_performance.average_grade(),
            "average_desired": self.desired_performance.average_grade()
        }


class PerformanceImpl(Performance):
    def average_grade(self):
        return sum(self.grades) / len(self.grades) if self.grades else 0
