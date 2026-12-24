import pytest

from campus.models import RegistrationError
from campus.service import EventService


@pytest.fixture
def service():
    s = EventService()
    s.add_event("AI Seminar", 2)
    return s


def test_add_and_list_event(service):
    assert [e.title for e in service.list_events()] == ["AI Seminar"]


def test_successful_registration(service):
    service.register(1, "Ali")
    assert service.get_event(1).seats_left == 1


def test_duplicate_registration(service):
    service.register(1, "Ali")
    with pytest.raises(RegistrationError, match="already"):
        service.register(1, "Ali")


def test_invalid_event_id(service):
    with pytest.raises(RegistrationError, match="Invalid event ID"):
        service.register(99, "Ali")


def test_capacity_limit(service):
    service.register(1, "Ali")
    service.register(1, "Sara")
    with pytest.raises(RegistrationError, match="full"):
        service.register(1, "Ahmed")


def test_cancellation(service):
    service.register(1, "Ali")
    service.cancel(1, "Ali")
    assert service.get_event(1).seats_left == 2


@pytest.mark.parametrize("name", ["", "   "])
def test_empty_name(service, name):
    with pytest.raises(RegistrationError, match="empty"):
        service.register(1, name)
