"""Command-line interface. Run with: python main.py"""
import hmac
import os
from getpass import getpass

from campus.models import RegistrationError
from campus.service import EventService

MENU = "\n1. List events  2. Register  3. Cancel  4. Add event (admin)  0. Exit"


def read_number(prompt: str) -> int:
    """Read a whole number; raise RegistrationError if it is not one."""
    try:
        return int(input(prompt))
    except ValueError:
        raise RegistrationError("Please enter a whole number.") from None


def is_admin() -> bool:
    """Ask for the PIN and compare it with CAMPUS_ADMIN_PIN."""
    expected = os.environ.get("CAMPUS_ADMIN_PIN", "")
    if not expected:
        print("Admin is disabled: CAMPUS_ADMIN_PIN is not set.")
        return False
    return hmac.compare_digest(getpass("Admin PIN: ").encode(), expected.encode())


def handle(choice: str, service: EventService) -> None:
    """Run one menu choice and print the result."""
    if choice == "1":
        events = service.list_events()
        for e in events:
            print(f"[{e.event_id}] {e.title} - seats left: {e.seats_left}/{e.capacity}")
        if not events:
            print("No events available.")
    elif choice == "2":
        service.register(read_number("Event ID: "), input("Student name: "))
        print("Registration successful.")
    elif choice == "3":
        service.cancel(read_number("Event ID: "), input("Student name: "))
        print("Registration cancelled.")
    elif choice == "4":
        if is_admin():
            event = service.add_event(input("Title: "), read_number("Capacity: "))
            print(f"Event added with ID {event.event_id}.")
        else:
            print("Access denied.")
    else:
        print("Invalid choice.")


def main() -> None:
    """Start the menu loop with two sample events."""
    service = EventService()
    service.add_event("AI Seminar", 2)
    service.add_event("Coding Contest", 30)
    try:
        while True:
            print(MENU)
            choice = input("Choice: ").strip()
            if choice == "0":
                break
            try:
                handle(choice, service)
            except RegistrationError as error:
                print(f"Error: {error}")
    except (EOFError, KeyboardInterrupt):
        print()
    print("Goodbye.")


if __name__ == "__main__":
    main()
