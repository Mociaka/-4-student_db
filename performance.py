from abc import ABC, abstractmethod

class Performance(ABC):
    def __init__(self,  grades):
        self.grades = grades

    @abstractmethod
    def average_grade(self):
        pass


class DesiredPerformance(Performance):
    def __init__(self, desired_grades):
        super().__init__( desired_grades)

    def average_grade(self):
        return sum(self.grades) / len(self.grades) if self.grades else 0
