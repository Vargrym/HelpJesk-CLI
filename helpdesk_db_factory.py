import sqlite3
from dataclasses import dataclass

class SQLiteFactory:
    def __init__(self, db_path="tickets.db"):
        self.db_path = db_path
        self._initialize_db()

    def _initialize_db(self):
        """Creates tables if they don't exist."""
        with self.get_connection() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS tickets (
                    id INTEGER PRIMARY KEY,
                    title TEXT,
                    status TEXT
                )
            """)

    def get_connection(self):
        """Returns a connection object."""
        return sqlite3.connect(self.db_path)

@dataclass    
class Ticket:
    title: str
    status: str
    id: int = None

def create_select_print():    
    ticketsToCreate = [Ticket("First Ticket", "Active"), Ticket("Second Ticket", "Closed"), Ticket("Third Ticket", "Invalid")]

    factory = SQLiteFactory()
    with factory.get_connection() as conn:
        ticket_data = [(t.title, t.status) for t in ticketsToCreate]
        conn.executemany(
                "INSERT INTO tickets (title, status) VALUES (?, ?)", 
                ticket_data
        )

        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM tickets WHERE status = 'Active'")
        activeCount = cursor.fetchone()[0]
        cursor.execute("SELECT DISTINCT title FROM tickets")
        uniqueTicketTitles = [row[0] for row in cursor.fetchall()]
        cursor.execute("SELECT * FROM tickets")
        allTickets = [Ticket(row[1], row[2], row[0]) for row in cursor.fetchall()]

        print(f"\nActive tickets: {activeCount}")
        print(f"\nUnique ticket titles: {', '.join(uniqueTicketTitles)}")
        allTicketPrintList = "\n".join([(f"Id:{printTicket.id} - Title:{printTicket.title} - Status:{printTicket.status}") for printTicket in allTickets])
        print(f"\nAll registered tickets:\n{allTicketPrintList}")

        cursor.execute("DELETE FROM tickets")
        cursor.execute("SELECT COUNT(*) FROM tickets")
        remainingTicketCount = cursor.fetchone()[0]
        print(f"Cleaned up database, remaining tickets: {remainingTicketCount}")

        conn.commit()

create_select_print()