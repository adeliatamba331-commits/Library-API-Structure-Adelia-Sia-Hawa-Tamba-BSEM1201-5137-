# Async Library Management System

A simple Python-based asynchronous library management system that simulates CRUD (Create, Read, Update, Delete) operations on books using Python's built-in `asyncio` module.

This project demonstrates how asynchronous programming can handle multiple operations concurrently, improving efficiency when managing tasks such as adding, updating, and deleting records.

---

## Features

- Add new books to the library
- Retrieve all books
- Update existing book details
- Delete books from the system
- Simulate concurrent users performing operations at the same time
- Demonstrates asynchronous task execution using `asyncio.gather()`

---

## Technologies Used

- Python 3
- Asyncio

---

## Project Structure

```bash
project/
│
├── main.py          # Main application file
└── README.md        # Project documentation
```

---

## Book Data Structure

Each book contains:

| Field | Type | Description |
|-------|------|-------------|
| id | Integer | Unique book identifier |
| title | String | Book title |
| author | String | Author name |
| category | String | Book category |
| available | Boolean | Availability status |

Example:

```python
{
    "id": 201,
    "title": "Web Development Basics",
    "author": "Mark Lee",
    "category": "IT",
    "available": True
}
```

---

## CRUD Operations

### 1. Create Book (POST)

Adds a new book to the system.

```python
await create_book(book_id, title, author, category)
```

Example:

```python
await create_book(203, "AI Fundamentals", "John Smith", "AI")
```

---

### 2. Get Books (GET)

Retrieves all books in the library.

```python
await get_books()
```

---

### 3. Update Book (PUT)

Updates the details of an existing book.

```python
await update_book(book_id, title, author, category)
```

Example:

```python
await update_book(201, "Advanced Web Development", "Mark Lee", "IT")
```

---

### 4. Delete Book (DELETE)

Removes a book from the system.

```python
await delete_book(book_id)
```

Example:

```python
await delete_book(202)
```

---

## How Async Execution Works

This project simulates multiple users performing operations simultaneously using:

```python
asyncio.gather()
```

The system runs:

- Creating a book → 5 seconds
- Updating a book → 4 seconds
- Deleting a book → 6 seconds

Instead of running sequentially, all tasks execute concurrently.

---

## Running the Project

### Step 1: Install Python

Make sure Python 3.8+ is installed.

Check version:

```bash
python --version
```

---

### Step 2: Run the Program

Execute:

```bash
python main.py
```

---

## Sample Output

```bash
Task 1 starting (Create Book)
Task 2 starting (Update Book)
Task 3 starting (Delete Book)

Adding new book: AI Fundamentals
Updating book 201...
Deleting book 202...

--- TASKS COMPLETED ---

Task 1 ended in 5 seconds
Task 2 ended in 4 seconds
Task 3 ended in 6 seconds

--- RESULTS ---
Book 'AI Fundamentals' added successfully
Book 201 updated successfully
Book 202 deleted successfully
```

---

## Learning Objectives

This project helps you understand:

- Asynchronous programming in Python
- Coroutines and `async` / `await`
- Concurrent task execution
- Simulating API-like CRUD operations
- Managing shared in-memory data

---

## Future Improvements

Possible enhancements:

- Connect to a real database
- Build REST APIs using FastAPI
- Add user authentication
- Implement book borrowing and return system
- Add logging and error handling

---

## Author

Developed as a Python asynchronous programming project for learning CRUD operations and concurrency.
