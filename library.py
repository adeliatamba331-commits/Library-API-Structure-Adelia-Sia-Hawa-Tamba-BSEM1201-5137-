import asyncio
from typing import Dict, List

# Simulated database of books
books: Dict[int, Dict[str, object]] = {
    201: {
        "id": 201,
        "title": "Web Development Basics",
        "author": "Mark Lee",
        "category": "IT",
        "available": True
    },
    202: {
        "id": 202,
        "title": "Data Structures",
        "author": "Sarah Kim",
        "category": "Computer Science",
        "available": True
    }
}


# POST /books (create book)
async def create_book(book_id: int, title: str, author: str, category: str) -> str:
    print(f"Adding new book: {title}")

    await asyncio.sleep(5)

    if book_id in books:
        return "Book already exists"

    books[book_id] = {
        "id": book_id,
        "title": title,
        "author": author,
        "category": category,
        "available": True
    }

    return f"Book '{title}' added successfully"


# GET /books (retrieve books)
async def get_books() -> List[Dict[str, object]]:
    print("Fetching all books...")

    await asyncio.sleep(3)

    return list(books.values())


# PUT /books (update full book)
async def update_book(book_id: int, title: str, author: str, category: str) -> str:
    print(f"Updating book {book_id}...")

    await asyncio.sleep(4)

    book = books.get(book_id)

    if book is None:
        return "Book not found"

    books[book_id] = {
        "id": book_id,
        "title": title,
        "author": author,
        "category": category,
        "available": book["available"]
    }

    return f"Book {book_id} updated successfully"


# DELETE /books (remove book)
async def delete_book(book_id: int) -> str:
    print(f"Deleting book {book_id}...")

    await asyncio.sleep(6)

    if book_id not in books:
        return "Book not found"

    del books[book_id]

    return f"Book {book_id} deleted successfully"


# Simulating multiple users
async def main() -> None:
    print("Task 1 starting (Create Book)")
    print("Task 2 starting (Update Book)")
    print("Task 3 starting (Delete Book)")

    results = await asyncio.gather(
        create_book(203, "AI Fundamentals", "John Smith", "AI"),
        update_book(201, "Advanced Web Development", "Mark Lee", "IT"),
        delete_book(202)
    )

    print("\n--- TASKS COMPLETED ---")

    print("Task 1 ended in 5 seconds")
    print("Task 2 ended in 4 seconds")
    print("Task 3 ended in 6 seconds")

    print("\n--- RESULTS ---")
    for result in results:
        print(result)


asyncio.run(main())