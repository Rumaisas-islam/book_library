# 📚 Book Library  

![Banner](banner.png)  

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)  
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)  
[![Tests](https://img.shields.io/badge/Tests-Passing-brightgreen)](tests/)  

A simple **Book Library Management System** built with Python.  
It allows you to add, view, search, edit, and delete books — all stored in a text file.  

---

## ✨ Features  

- ➕ Add a new book (Title, Author, Year)  
- 📖 View all saved books  
- 🔍 Search for a book by **title**, **author**, or **year**  
- ✏️ Edit book details  
- ❌ Delete a book record  
- 💾 Data saved in `books.txt` with auto backup  

---

## ⚙️ Installation  

Clone the repository:  

```bash
git clone https://github.com/Rumaisas-islam/book_library.git
cd book_library
```

Make sure you have **Python 3.10+** installed.

---

## 🚀 Usage

Run the program:

```bash
python library.py
```

### Example Menu

```text
Welcome To The Book Library

1. ➕ Add a new book
2. 🔍 Search book
3. ❌ Delete book
4. ✏️ Edit book
5. 📖 View all titles
6. 📚 View all books (detailed)
7. 🚪 Exit
```

---

## 🔍 Example: Searching by Author

```text
Enter your choice(1-7): 2
Search by (title/author/year): author
Enter the author to search book: Guido

Book Record Match:
Title: Python
Author: Guido
Year: 1991
---------------------------
```

---

## 🧪 Running Tests

Automated tests are included in the `tests/` folder.
Run them using:

```bash
python -m unittest discover tests
```

---

## 📄 License

This project is licensed under the MIT License – see the [LICENSE](LICENSE) file for details.