# Community Library Management System

A simple library application made with Python 3, FastAPI and MySQL.
You can display, add, edit, delete, borrow and return books.

## Project files

| File | Work |
|---|---|
| `schema.sql` | Creates the `community_library` database and the `books` table |
| `config_example.py` | Sample database settings (no real password) |
| `model/book.py` | `Book` class: book data and display |
| `repository/library_database.py` | `LibraryDatabase` class: all SQL queries |
| `service/library_service.py` | `LibraryService` class: library rules and messages |
| `controller/library_controller.py` | API addresses (URLs) |
| `schema.py` | Shape of the data coming from and going to the frontend |
| `main.py` | Starts the program |
| `index.html`, `style.css`, `script.js` | Frontend |

A request moves in this order:

`script.js -> controller -> service -> repository -> MySQL`

## How to run

1. Install MySQL Server from the official MySQL site and start it.
   Check that you can connect with MySQL Workbench.
2. Open `schema.sql` in MySQL Workbench and run it once.
3. Copy `config_example.py`, name the copy `config.py`, and write your MySQL
   password in it.
4. Open a terminal in this folder and install the packages:

   ```
   pip install -r requirements.txt
   ```

5. Start the program:

   ```
   python main.py
   ```

   You should see `Connected to MySQL successfully.` On the first run, five
   sample books are added.
6. Keep the terminal open and open `index.html` in a browser.
   Internet is needed for the Bootstrap design.
7. Press `Ctrl + C` in the terminal to stop the program.

## Test checklist

| Test | Expected result |
|---|---|
| Open the page after the first run | Five sample books appear |
| Borrow book 1 | Status changes to Borrowed |
| Borrow book 1 again | "already borrowed" message |
| Return book 1 | Status changes to Available |
| Return book 1 again | "already available" message |
| Borrow, return, edit or delete ID 999 | "No book found with ID 999" |
| Click a menu button without a Book ID | "Please enter a valid Book ID first" message |
| Add a book with an empty title or author | "Title and author cannot be empty" |
| Borrow a book, stop and start `main.py`, refresh the page | The status is still Borrowed |

## Common problems

- `No module named 'config'`: step 3 is not done.
- `Access denied`: the user or password in `config.py` is wrong.
- `Unknown database`: step 2 is not done.
- `Can't connect to MySQL server`: MySQL Server is not running.

## Before submitting

Do not submit `config.py`, because it contains your real password.
