// Address of the backend
const API_URL = "http://127.0.0.1:8000/books";

// Remembers which book is open in the edit form (null means none)
let editingBookId = null;

// ---------- 1. Display all books in the table ----------
async function displayBooks() {
  const books = await sendRequest("GET", "");
  if (books === null) return;

  const table = document.getElementById("book-table");
  table.innerHTML = ""; // clear the old rows

  for (const book of books) {
    const row = table.insertRow();
    row.insertCell().innerText = book.book_id;
    row.insertCell().innerText = book.title;
    row.insertCell().innerText = book.author;

    const badge = document.createElement("span");
    badge.innerText = book.status;
    badge.className =
      book.status === "Available" ? "badge bg-success" : "badge bg-danger";
    row.insertCell().append(badge);
  }
}

// ---------- 2. Add a new book ----------
document
  .getElementById("add-form")
  .addEventListener("submit", async function (event) {
    event.preventDefault(); // stop the page from reloading

    const result = await sendRequest("POST", "", {
      title: document.getElementById("title").value,
      author: document.getElementById("author").value,
    });
    if (result === null) return;

    document.getElementById("add-form").reset();
    finishAction(result);
  });

// ---------- 3. Library menu: borrow, return, delete ----------
// Each menu button calls this function with its own choice
function chooseMenu(choice) {
  const bookId = document.getElementById("book-id").value;
  if (bookId === "") {
    showMessage("Please enter a valid Book ID first.", "danger");
    return;
  }

  if (choice === "borrow") borrowBook(bookId);
  else if (choice === "return") returnBook(bookId);
  else if (choice === "delete") deleteBook(bookId);
  else showMessage("Invalid menu choice.", "danger");
}

async function borrowBook(bookId) {
  finishAction(await sendRequest("PATCH", `/${bookId}/borrow`));
}

async function returnBook(bookId) {
  finishAction(await sendRequest("PATCH", `/${bookId}/return`));
}

async function deleteBook(bookId) {
  if (!confirm("Delete book with ID " + bookId + "?")) return;
  const result = await sendRequest("DELETE", "/" + bookId);
  if (result !== null && editingBookId === Number(bookId)) closeEditForm();
  finishAction(result);
}

// ---------- 4. Edit a book: search by ID, then update ----------
document
  .getElementById("search-form")
  .addEventListener("submit", function (event) {
    event.preventDefault();
    searchBook(document.getElementById("search-id").value);
  });

document
  .getElementById("edit-form")
  .addEventListener("submit", function (event) {
    event.preventDefault();
    updateBook();
  });

// Find the book and show its data in the edit form
async function searchBook(bookId) {
  closeEditForm();
  if (bookId === "") {
    showMessage("Please enter a valid Book ID first.", "danger");
    return;
  }

  const book = await sendRequest("GET", "/" + bookId);
  if (book === null) return;

  editingBookId = book.book_id;
  document.getElementById("edit-title").value = book.title;
  document.getElementById("edit-author").value = book.author;
  document.getElementById("edit-form").classList.remove("d-none");
  document.getElementById("message").classList.add("d-none"); // hide any old message
}

// Save the changed title and author
async function updateBook() {
  const result = await sendRequest("PATCH", "/" + editingBookId, {
    title: document.getElementById("edit-title").value,
    author: document.getElementById("edit-author").value,
  });
  if (result === null) return;

  closeEditForm();
  document.getElementById("search-form").reset();
  finishAction(result);
}

function closeEditForm() {
  editingBookId = null;
  document.getElementById("edit-form").classList.add("d-none");
}

// ---------- Small helper functions ----------

// Call the backend. Returns the data, or shows the error and returns null.
async function sendRequest(method, path, data) {
  const options = { method: method };
  if (data) {
    options.headers = { "Content-Type": "application/json" };
    options.body = JSON.stringify(data);
  }

  try {
    const response = await fetch(API_URL + path, options);
    const result = await response.json();
    if (response.ok) return result;

    // Our own errors are text; FastAPI validation errors are a list
    const isText = typeof result.detail === "string";
    showMessage(isText ? result.detail : result.detail[0].msg, "danger");
  } catch (error) {
    showMessage(
      "Cannot get an answer from the backend. Check main.py and MySQL.",
      "danger",
    );
  }
  return null;
}

// Show the success message and reload the table
function finishAction(result) {
  if (result === null) return;
  showMessage(result.message, "success");
  displayBooks();
}

// type = "success" (green) or "danger" (red)
function showMessage(text, type) {
  const message = document.getElementById("message");
  message.innerText = text;
  message.className = "alert alert-" + type;
}

// Load the book list as soon as the page opens
displayBooks();
