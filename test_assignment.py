
import unittest
from datetime import date, timedelta

from assignment import Assignment


class TestAssignment(unittest.TestCase):

    def setUp(self):
        self.assignment = Assignment(
            title="Python Project",
            subject="Programming",
            due_date=date.today() + timedelta(days=2)
        )

    def test_assignment_creation(self):
        self.assertEqual(
            self.assignment.title,
            "Python Project"
        )

    def test_empty_title(self):
        with self.assertRaises(ValueError):
            Assignment(
                title="",
                subject="Programming",
                due_date=date.today()
            )

    def test_overdue_assignment(self):
        assignment = Assignment(
            title="Old Assignment",
            subject="Python",
            due_date=date.today() - timedelta(days=2)
        )

        self.assertTrue(assignment.is_overdue())

    def test_completed_assignment_is_not_overdue(self):
        assignment = Assignment(
            title="Completed Work",
            subject="Python",
            due_date=date.today() - timedelta(days=2),
            completed=True
        )

        self.assertFalse(assignment.is_overdue())

    def test_mark_completed(self):
        self.assignment.mark_completed()

        self.assertTrue(self.assignment.completed)

    def test_pending_status(self):
        self.assertEqual(
            self.assignment.get_status(),
            "Pending"
        )


if __name__ == "__main__":
    unittest.main()
