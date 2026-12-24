import pytest

from campus.models import RegistrationError
from campus.service import MAX_TEXT_LENGTH, EventService


@pytest.fixture
def service():
    s = EventService()
    s.add_event("Workshop", 1)
    return s


def test_duplicate_ignores_case_and_spaces(service):
    service.register(1, "Ali Khan")
    with pytest.raises(RegistrationError, match="already"):
        service.register(1, "  ali   KHAN ")


def test_cancel_frees_the_last_seat(service):
    service.register(1, "Ali")
    assert service.list_events() == []
    service.cancel(1, "Ali")
    service.register(1, "Sara")


def test_name_length_boundary(service):
    with pytest.raises(RegistrationError, match="longer"):
        service.register(1, "a" * (MAX_TEXT_LENGTH + 1))
    service.register(1, "a" * MAX_TEXT_LENGTH)


@pytest.mark.parametrize("capacity", [0, -1, 2.5, True])
def test_bad_capacity(service, capacity):
    with pytest.raises(RegistrationError):
        service.add_event("Bad", capacity)


def test_control_characters_rejected(service):
    with pytest.raises(RegistrationError, match="invalid"):
        service.register(1, "Ali\x1b[2J")


def test_cancel_unknown_student(service):
    with pytest.raises(RegistrationError, match="not registered"):
        service.cancel(1, "Nobody")
