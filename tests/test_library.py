import sys
import os
import unittest
from unittest.mock import patch
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from library import Library


class TestLibrary(unittest.TestCase):
    def setUp(self):
        self.library = Library("test_books.txt")
        # clean test file before every test
        open(self.library.filename, "w").close()

    @patch("builtins.input", side_effect=["Python", "Guido", "1991"])
    def test_add_book(self, mock_inputs):
        self.library.add_book()
        with open(self.library.filename, "r", encoding="UTF-8") as f:
            content = f.read()
        self.assertIn("Python", content)
        self.assertIn("Guido", content)
        self.assertIn("1991", content)

    @patch("builtins.input", side_effect=["Python", "Guido", "1991"])
    def test_view_all_books(self, mock_inputs):
        self.library.add_book()
        # Capture printed output
        from io import StringIO
        import sys
        captured = StringIO()
        sys.stdout = captured
        self.library.view_all_books()
        sys.stdout = sys.__stdout__
        output = captured.getvalue()
        self.assertIn("Python", output)

    @patch("builtins.input", side_effect=["Python", "Guido", "1991"])
    def test_view_all_titles(self, mock_inputs):
        self.library.add_book()
        from io import StringIO
        captured = StringIO()
        sys.stdout = captured
        self.library.view_all_titles()
        sys.stdout = sys.__stdout__
        self.assertIn("Python", captured.getvalue())

    @patch("builtins.input", side_effect=["Python", "Guido", "1991", "Python"])
    def test_search_book_found(self, mock_inputs):
        self.library.add_book()
        from io import StringIO
        captured = StringIO()
        sys.stdout = captured
        self.library.search_book("Title")
        sys.stdout = sys.__stdout__
        self.assertIn("Python", captured.getvalue())

    @patch("builtins.input", side_effect=["Python", "Guido", "1991", "Java"])
    def test_search_book_not_found(self, mock_inputs):
        self.library.add_book()
        from io import StringIO
        captured = StringIO()
        sys.stdout = captured
        self.library.search_book("Title")
        sys.stdout = sys.__stdout__
        self.assertIn("No book found", captured.getvalue())

    @patch("builtins.input", side_effect=["Python", "Guido", "1991", "Python", "yes"])
    def test_delete_book(self, mock_inputs):
        self.library.add_book()
        self.library.delete_book("Title")
        with open(self.library.filename, "r", encoding="UTF-8") as f:
            content = f.read()
        self.assertNotIn("Python", content)

    @patch("builtins.input", side_effect=[
        "Python", "Guido", "1991",   # Add
        "Python", "yes",             # Match & confirm edit
        "NewPython", "NewGuido", "2000"  # New details
    ])
    def test_edit_book(self, mock_inputs):
        self.library.add_book()
        self.library.edit_book("Title")
        with open(self.library.filename, "r", encoding="UTF-8") as f:
            content = f.read()
        self.assertIn("NewPython", content)
        self.assertIn("2000", content)


if __name__ == "__main__":
    unittest.main()
