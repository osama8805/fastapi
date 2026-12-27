import pytest

from fastapi.utils import is_body_allowed_for_status_code


@pytest.mark.parametrize(
    "status_code",
    [None, "default", "1XX", "2XX", "3XX", "4XX", "5XX", 200, 201, 400, "200", "404"],
)
def test_a_body_is_allowed_for_these(status_code):
    assert is_body_allowed_for_status_code(status_code) is True


@pytest.mark.parametrize("status_code", [204, 205, 304, "204", "304"])
def test_a_body_is_refused_where_the_specification_refuses_one(status_code):
    assert is_body_allowed_for_status_code(status_code) is False


@pytest.mark.parametrize("status_code", [100, 101, 199])
def test_an_informational_code_below_two_hundred_carries_no_body(status_code):
    assert is_body_allowed_for_status_code(status_code) is False

<!-- review probe 2026-12-27T13:42:35Z -->

<!-- delivery probe 2026-12-27T13:49:02Z -->

<!-- head moved for the acceptance review 2026-12-27T18:00:17Z -->
