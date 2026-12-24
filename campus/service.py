"""Business rules. This module does no printing or keyboard input."""
from campus.models import Event, RegistrationError

MAX_TEXT_LENGTH = 60


def clean_text(value: str, label: str) -> str:
    """Return value with extra spaces removed.

    Raises:
        RegistrationError: if the text is empty, too long, or has
            non-printable characters.
    """
    if not value.isprintable() and value != "":
        raise RegistrationError(f"{label} contains invalid characters.")
    text = " ".join(value.split())
    if not text:
        raise RegistrationError(f"{label} cannot be empty.")
    if len(text) > MAX_TEXT_LENGTH:
        raise RegistrationError(f"{label} is longer than {MAX_TEXT_LENGTH} characters.")
    return text


class EventService:
    """Keeps events in memory (data is lost when the program closes)."""

    def __init__(self) -> None:
        self._events: dict[int, Event] = {}

    def add_event(self, title: str, capacity: int) -> Event:
        """Create, store and return a new event.

        Raises:
            RegistrationError: if the title is invalid or capacity is not
                a positive whole number.
        """
        title = clean_text(title, "Title")
        if type(capacity) is not int or capacity < 1:
            raise RegistrationError("Capacity must be a positive whole number.")
        event = Event(len(self._events) + 1, title, capacity)
        self._events[event.event_id] = event
        return event

    def list_events(self) -> list[Event]:
        """Return the events that still have free seats."""
        return [e for e in self._events.values() if e.seats_left > 0]

    def get_event(self, event_id: int) -> Event:
        """Return the event with this ID.

        Raises:
            RegistrationError: if the ID does not exist.
        """
        if event_id not in self._events:
            raise RegistrationError("Invalid event ID.")
        return self._events[event_id]

    def register(self, event_id: int, name: str) -> None:
        """Register a student (changes the event's student list).

        Raises:
            RegistrationError: invalid ID or name, duplicate, or event full.
        """
        event = self.get_event(event_id)
        name = clean_text(name, "Student name")
        key = name.casefold()
        if key in event.students:
            raise RegistrationError("Student is already registered.")
        if len(event.students) >= event.capacity:
            raise RegistrationError("Event is full.")
        event.students[key] = name

    def cancel(self, event_id: int, name: str) -> None:
        """Remove a registration (changes the event's student list).

        Raises:
            RegistrationError: invalid ID or name, or student not registered.
        """
        event = self.get_event(event_id)
        key = clean_text(name, "Student name").casefold()
        if key not in event.students:
            raise RegistrationError("Student is not registered for this event.")
        del event.students[key]
