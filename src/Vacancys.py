class Vacancy:
    __slots__ = ('name', 'description', 'url', 'salary_from', 'salary_to')
    name: str
    description: str
    url: str
    salary_from: int
    salary_to: int

    def __init__(self, name: str, description: str, url: str, salary_from: int, salary_to: int):
        self.name = name
        self.description = description
        self.url = url
        self.salary_from = self.__validate_salary(salary_from)
        self.salary_to = self.__validate_salary(salary_to)

    def __repr__(self):
        return (f"\nName: {self.name}\n"
                f"Description: {self.description}\n"
                f"URL: {self.url}\n"
                f"Salary from: {self.salary_from}\n"     
                f"Salary_to: {self.salary_to}\n")

    def to_dict(self):
        """Преобразует объект в словарь для сохранения в JSON"""
        return {
            "name": self.name,
            "description": self.description,
            "url": self.url,
            "salary_from": self.salary_from,
            "salary_to": self.salary_to
        }

    def __validate_salary(self, salary):
        if isinstance(salary, int):
            return salary
        elif isinstance(salary, str):
            return int(salary)

    def __lt__(self, other):
        salary_from_self = self.salary_from if self.salary_from is not None else 0
        salary_from_other = other.salary_from if other.salary_from is not None else 0
        return salary_from_self < salary_from_other

    @classmethod
    def cast_to_object_list(cls, vac_data):
        instanses = []
        for data in vac_data:
            name = data['name']
            description = data.get('snippet', {}).get('requirement', 'Описание не указано!')
            url = data.get("alternate_url")
            salary = data.get("salary", {})
            if salary is None:
                salary_from = 0
                salary_to = 0
            else:
                salary_from = salary.get("from") or 0
                salary_to = salary.get("to") or 0
            instanses.append(cls(name, description, url, salary_from, salary_to))
        return instanses