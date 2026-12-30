
import unittest
import tempfile
import io
from pathlib import Path
from contextlib import redirect_stdout
from unittest.mock import patch

import app


class TestTodoCLI(unittest.TestCase):

    def setUp(self):
        app.todos.clear()
        self.temp_dir = tempfile.TemporaryDirectory()
        self.original_file = app.CSV_FILE
        app.CSV_FILE = Path(self.temp_dir.name) / "todos.csv"

    def tearDown(self):
        app.todos.clear()
        app.CSV_FILE = self.original_file
        self.temp_dir.cleanup()

    def test_add_one_task(self):
        app.add_one_task("Revisar inventario")
        self.assertEqual(app.todos, ["Revisar inventario"])

    def test_multiple_tasks(self):
        app.add_one_task("Task 1")
        app.add_one_task("Task 2")
        app.add_one_task("Task 3")
        self.assertEqual(len(app.todos), 3)

    def test_empty_task(self):
        app.add_one_task("")
        self.assertEqual(app.todos, [])

    def test_print_list(self):
        app.todos.extend(["Task 1", "Task 2"])

        output = io.StringIO()

        with redirect_stdout(output):
            app.print_list()

        self.assertIn("1. Task 1", output.getvalue())
        self.assertIn("2. Task 2", output.getvalue())

    def test_delete_task(self):
        app.todos.extend(["Task 1", "Task 2", "Task 3"])
        app.delete_task(2)
        self.assertEqual(app.todos, ["Task 1", "Task 3"])

    def test_invalid_delete(self):
        app.todos.append("Task 1")
        app.delete_task(5)
        self.assertEqual(app.todos, ["Task 1"])

    def test_save_todos(self):
        app.todos.extend(["Task 1", "Task 2"])
        app.save_todos()

        self.assertTrue(app.CSV_FILE.exists())
        self.assertEqual(
            app.CSV_FILE.read_text(encoding="utf-8"),
            "Task 1\nTask 2\n"
        )

    def test_load_todos(self):
        app.todos.extend(["Task 1", "Task 2"])
        app.save_todos()
        app.todos.clear()
        app.load_todos()

        self.assertEqual(app.todos, ["Task 1", "Task 2"])

    def test_cli(self):
        with patch("builtins.input", side_effect=[
            "1", "Task 1",
            "1", "Task 2",
            "2",
            "3", "1",
            "4",
            "5",
            "6"
        ]):
            app.main()

        self.assertEqual(app.todos, ["Task 2"])


if __name__ == "__main__":
    unittest.main()
