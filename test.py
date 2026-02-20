import tkinter as tk
from tkinter import messagebox
from datetime import datetime, timedelta

# Book class to store book information
class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_borrowed = False
        self.borrower = ""
        self.due_date = None

# Library system with pre-loaded books
library_books = [
    Book("The Great Gatsby", "F. Scott Fitzgerald", "ISBN001"),
    Book("To Kill a Mockingbird", "Harper Lee", "ISBN002"),
    Book("1984", "George Orwell", "ISBN003")
]

# Create main window
root = tk.Tk()
root.title("Mini Library System")
root.geometry("600x500")

# Title label
title_label = tk.Label(root, text="📚 Library Management System", 
                       font=("Arial", 18, "bold"), fg="#2c3e50")
title_label.pack(pady=20)

# Frame for book list
list_frame = tk.Frame(root)
list_frame.pack(pady=10, padx=20, fill="both", expand=True)

# Listbox to display books
book_listbox = tk.Listbox(list_frame, height=10, width=70, font=("Courier", 10))
book_listbox.pack(side="left", fill="both", expand=True)

# Scrollbar for listbox
scrollbar = tk.Scrollbar(list_frame)
scrollbar.pack(side="right", fill="y")
book_listbox.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=book_listbox.yview)

# Function to update the book list display
def update_book_list():
    book_listbox.delete(0, tk.END)
    for i, book in enumerate(library_books):
        status = "❌ BORROWED" if book.is_borrowed else "✅ AVAILABLE"
        display_text = f"{i+1}. {book.title:<30} by {book.author:<25} [{status}]"
        book_listbox.insert(tk.END, display_text)

# Frame for borrower input
input_frame = tk.Frame(root)
input_frame.pack(pady=20)

tk.Label(input_frame, text="Your Name:", font=("Arial", 10)).grid(row=0, column=0, padx=5)
borrower_entry = tk.Entry(input_frame, width=30, font=("Arial", 10))
borrower_entry.grid(row=0, column=1, padx=5)

# Function to borrow a book
def borrow_book():
    selection = book_listbox.curselection()
    if not selection:
        messagebox.showwarning("No Selection", "Please select a book to borrow!")
        return
    
    borrower_name = borrower_entry.get().strip()
    if not borrower_name:
        messagebox.showwarning("No Name", "Please enter your name!")
        return
    
    book_index = selection[0]
    book = library_books[book_index]
    
    if book.is_borrowed:
        messagebox.showerror("Already Borrowed", 
                           f"'{book.title}' is already borrowed by {book.borrower}\n"
                           f"Due date: {book.due_date}")
    else:
        book.is_borrowed = True
        book.borrower = borrower_name
        book.due_date = (datetime.now() + timedelta(days=14)).strftime("%Y-%m-%d")
        
        messagebox.showinfo("Success", 
                          f"You borrowed '{book.title}'!\n"
                          f"Please return by: {book.due_date}")
        borrower_entry.delete(0, tk.END)
        update_book_list()

# Function to return a book
def return_book():
    selection = book_listbox.curselection()
    if not selection:
        messagebox.showwarning("No Selection", "Please select a book to return!")
        return
    
    book_index = selection[0]
    book = library_books[book_index]
    
    if not book.is_borrowed:
        messagebox.showinfo("Not Borrowed", f"'{book.title}' is not currently borrowed!")
    else:
        borrower = book.borrower
        book.is_borrowed = False
        book.borrower = ""
        book.due_date = None
        
        messagebox.showinfo("Returned", 
                          f"'{book.title}' has been returned by {borrower}.\n"
                          f"Thank you!")
        update_book_list()

# Function to show book details
def show_details():
    selection = book_listbox.curselection()
    if not selection:
        messagebox.showwarning("No Selection", "Please select a book to view details!")
        return
    
    book_index = selection[0]
    book = library_books[book_index]
    
    details = f"Title: {book.title}\n"
    details += f"Author: {book.author}\n"
    details += f"ISBN: {book.isbn}\n"
    details += f"Status: {'Borrowed' if book.is_borrowed else 'Available'}\n"
    
    if book.is_borrowed:
        details += f"Borrowed by: {book.borrower}\n"
        details += f"Due date: {book.due_date}"
    
    messagebox.showinfo("Book Details", details)

# Button frame
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

borrow_btn = tk.Button(button_frame, text="Borrow Book", command=borrow_book, 
                       bg="#3498db", fg="white", font=("Arial", 11, "bold"), 
                       width=15, height=2)
borrow_btn.grid(row=0, column=0, padx=10)

return_btn = tk.Button(button_frame, text="Return Book", command=return_book, 
                       bg="#2ecc71", fg="white", font=("Arial", 11, "bold"), 
                       width=15, height=2)
return_btn.grid(row=0, column=1, padx=10)

details_btn = tk.Button(button_frame, text="View Details", command=show_details, 
                        bg="#9b59b6", fg="white", font=("Arial", 11, "bold"), 
                        width=15, height=2)
details_btn.grid(row=0, column=2, padx=10)

# Initialize the book list
update_book_list()

# Start the application
root.mainloop()