"""Data classes and errors for Campus Event Registration."""
from dataclasses import dataclass, field


class RegistrationError(Exception):
    """Raised when a request breaks a validation or business rule."""


@dataclass
class Event:
    """One campus event.

    Attributes:
        event_id: Unique positive number.
        title: Event name.
        capacity: Maximum number of registrations.
        students: Registered students, keyed by lower-case name.
    """
    event_id: int
    title: str
    capacity: int
    students: dict[str, str] = field(default_factory=dict)

    @property
    def seats_left(self) -> int:
        """Return the number of free seats."""
        return self.capacity - len(self.students)
