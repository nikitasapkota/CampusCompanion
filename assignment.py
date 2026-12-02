
# from dataclasses import dataclass
# from datetime import date


# @dataclass
# class Assignment:
#     title: str
#     subject: str
#     due_date: date
#     completed: bool = False

#     def __post_init__(self):
#         if not isinstance(self.title, str) or not self.title.strip():
#             raise ValueError("Assignment title cannot be empty.")

#         if not isinstance(self.subject, str) or not self.subject.strip():
#             raise ValueError("Subject cannot be empty.")

#         if not isinstance(self.due_date, date):
#             raise TypeError("Due date must be a date object.")

#         if not isinstance(self.completed, bool):
#             raise TypeError("Completed must be True or False.")

#     def is_overdue(self, today=None):
#         if today is None:
#             today = date.today()

#         return self.due_date < today and not self.completed

#     def mark_completed(self):
#         self.completed = True

#     def get_status(self):
#         if self.completed:
#             return "Completed"

#         if self.is_overdue():
#             return "Overdue"

#         return "Pending"
from dataclasses import dataclass
from datetime import date
from typing import Literal


@dataclass
class Assignment:
    title: str
    subject: str
    due_date: date
    completed: bool = False
    priority: Literal["High", "Medium", "Low"] = "Medium"

    def __post_init__(self):
        if not isinstance(self.title, str) or not self.title.strip():
            raise ValueError("Assignment title cannot be empty.")

        if not isinstance(self.subject, str) or not self.subject.strip():
            raise ValueError("Subject cannot be empty.")

        if not isinstance(self.due_date, date):
            raise TypeError("Due date must be a date object.")

        if not isinstance(self.completed, bool):
            raise TypeError("Completed must be True or False.")

        if self.priority not in ("High", "Medium", "Low"):
            raise ValueError("Priority must be High, Medium, or Low.")

    def is_overdue(self, today=None):
        if today is None:
            today = date.today()

        return self.due_date < today and not self.completed

    def mark_completed(self):
        self.completed = True

    def get_status(self):
        if self.completed:
            return "Completed"

        if self.is_overdue():
            return "Overdue"

        return "Pending"

    def get_priority(self):
        return self.priority

    def update_priority(self, new_priority):
        if new_priority not in ("High", "Medium", "Low"):
            raise ValueError("Priority must be High, Medium, or Low.")

        self.priority = new_priority