Python 3.12.6 (tags/v3.12.6:a4a2d2b, Sep  6 2024, 20:11:23) [MSC v.1940 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
import mysql.connector

# ---------------------- CONNECT TO DATABASE ----------------------
con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="movie_system"
)

cursor = con.cursor()

# ---------------------- ADD MOVIE ----------------------
def add_movie():
    title = input("Enter movie title: ")
    lang = input("Enter language: ")

    cursor.execute("INSERT INTO movies(title, language) VALUES (%s, %s)", (title, lang))
    con.commit()

    movie_id = cursor.lastrowid

    # Create 20 seats for each movie
    for i in range(1, 21):
        seat_number = f"S{i}"
        cursor.execute("INSERT INTO seats(movie_id, seat_number) VALUES (%s, %s)", (movie_id, seat_number))
    
    con.commit()

    print("Movie added with 20 seats!")

# ---------------------- VIEW MOVIE LIST ----------------------
def view_movies():
    cursor.execute("SELECT * FROM movies")
    result = cursor.fetchall()

    print("\n--- Movie List ---")
    for row in result:
        print(row[0], "-", row[1], "(", row[2], ")")

# ---------------------- BOOK TICKET ----------------------
def book_ticket():
    view_movies()
    movie_id = int(input("\nEnter Movie ID to book: "))

    cursor.execute("SELECT seat_number FROM seats WHERE movie_id=%s AND status='free'", (movie_id,))
    seats = cursor.fetchall()

    if not seats:
        print("No seats available!")
        return

    print("\nAvailable Seats:")
    for s in seats:
        print(s[0], end=" ")

    seat_choice = input("\nEnter seat number to book: ")

    cursor.execute(
        "UPDATE seats SET status='booked' WHERE movie_id=%s AND seat_number=%s AND status='free'",
        (movie_id, seat_choice)
    )
    con.commit()

    if cursor.rowcount > 0:
        print("Ticket Booked Successfully!")
    else:
        print("Seat already booked or invalid!")

# ---------------------- CANCEL TICKET ----------------------
def cancel_ticket():
    movie_id = int(input("Enter movie ID: "))
...     seat_no = input("Enter seat number to cancel: ")
... 
...     cursor.execute(
...         "UPDATE seats SET status='free' WHERE movie_id=%s AND seat_number=%s AND status='booked'",
...         (movie_id, seat_no)
...     )
...     con.commit()
... 
...     if cursor.rowcount > 0:
...         print("Ticket Cancelled Successfully!")
...     else:
...         print("Invalid seat or already free!")
... 
... # ---------------------- MAIN MENU ----------------------
... while True:
...     print("\n=== Movie Ticket Booking System ===")
...     print("1. Add Movie")
...     print("2. View Movie List")
...     print("3. Book Ticket")
...     print("4. Cancel Ticket")
...     print("5. Exit")
... 
...     ch = int(input("Enter choice: "))
... 
...     if ch == 1:
...         add_movie()
...     elif ch == 2:
...         view_movies()
...     elif ch == 3:
...         book_ticket()
...     elif ch == 4:
...         cancel_ticket()
...     elif ch == 5:
...         break
...     else:
...         print("Invalid choice!")
