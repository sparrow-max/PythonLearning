"""Shared model for the Chapter 8 student-management case study."""


class Student:
    """Represent one student in the school system."""

    school_name = "Python Academy"

    def __init__(self, student_id: str, name: str, age: int) -> None:
        if not student_id.strip():
            raise ValueError("student_id must not be empty")
        if age <= 0:
            raise ValueError("age must be positive")
        self.student_id = student_id
        self.name = name
        self.age = age

    def update(self, name: str | None = None, age: int | None = None) -> None:
        """Update supplied fields while keeping omitted fields unchanged."""
        if name is not None:
            self.name = name
        if age is not None:
            if age <= 0:
                raise ValueError("age must be positive")
            self.age = age

    def __str__(self) -> str:
        return f"{self.student_id} | {self.name} | age={self.age}"

    def __repr__(self) -> str:
        return f"Student({self.student_id!r}, {self.name!r}, {self.age!r})"

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Student) and self.student_id == other.student_id


class School:
    """Store and manage Student objects by their unique IDs."""

    def __init__(self, name: str) -> None:
        self.name = name
        self._students: dict[str, Student] = {}

    def add_student(self, student: Student) -> bool:
        """Add a student; return False when the ID already exists."""
        if student.student_id in self._students:
            return False
        self._students[student.student_id] = student
        return True

    def get_student(self, student_id: str) -> Student | None:
        """Return one student or None when the ID is unknown."""
        return self._students.get(student_id)

    def update_student(
        self,
        student_id: str,
        name: str | None = None,
        age: int | None = None,
    ) -> bool:
        """Update one existing student and report whether it was found."""
        student = self.get_student(student_id)
        if student is None:
            return False
        student.update(name=name, age=age)
        return True

    def remove_student(self, student_id: str) -> bool:
        """Remove one student and report whether it existed."""
        if student_id not in self._students:
            return False
        del self._students[student_id]
        return True

    def search_by_name(self, keyword: str) -> list[Student]:
        """Return students whose names contain keyword, case-insensitively."""
        lowered_keyword = keyword.lower()
        return [
            student
            for student in self._students.values()
            if lowered_keyword in student.name.lower()
        ]

    def list_students(self) -> list[Student]:
        """Return students sorted by ID without exposing the internal dict."""
        return [self._students[key] for key in sorted(self._students)]

    def __len__(self) -> int:
        return len(self._students)

    def __str__(self) -> str:
        return f"{self.name} ({len(self)} students)"


if __name__ == "__main__":
    demo_school = School("Demo Academy")
    demo_school.add_student(Student("S001", "Alice", 20))
    print(demo_school)
    print(demo_school.list_students())
