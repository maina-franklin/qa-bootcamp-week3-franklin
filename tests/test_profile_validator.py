import pytest
from profile_validator import is_notified


@pytest.mark.parametrize(
    "user, expected",
    [
        (
            {
                "id": 1,
                "username": "maina_franklin",
                "settings": {"notifications": True},
            },
            True,
        ),
        (
            {"id": 2, "username": "maina_franklin"},
            False,
        ),
        (
            {"id": 3, "username": "Albert_Camus", "settings": {}},
            False,
        ),
        (
            {
                "id": 4,
                "username": "Soren_Kierkegaard",
                "settings": {"notifications": False},
            },
            False,
        ),
    ],
)
def test_is_notified(user, expected):
  assert is_notified(user) is expected