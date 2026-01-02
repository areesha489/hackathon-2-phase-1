"""Unit tests for validation functions."""

import pytest

from src.lib.validators import (
    validate_category,
    validate_description,
    validate_priority,
    validate_task_id,
    validate_title,
)


class TestValidatePriority:
    """Tests for priority validation."""

    def test_valid_high(self):
        assert validate_priority("high") == "high"

    def test_valid_medium(self):
        assert validate_priority("medium") == "medium"

    def test_valid_low(self):
        assert validate_priority("low") == "low"

    def test_valid_none(self):
        assert validate_priority(None) is None

    def test_valid_empty_string(self):
        assert validate_priority("") is None

    def test_valid_strips_whitespace(self):
        assert validate_priority("  high  ") == "high"

    def test_valid_case_insensitive(self):
        assert validate_priority("HIGH") == "high"
        assert validate_priority("Medium") == "medium"
        assert validate_priority("LOW") == "low"

    def test_invalid_value(self):
        with pytest.raises(ValueError, match="Priority must be"):
            validate_priority("urgent")

    def test_invalid_number(self):
        with pytest.raises(ValueError, match="Priority must be"):
            validate_priority("1")


class TestValidateCategory:
    """Tests for category validation."""

    def test_valid_category(self):
        assert validate_category("work") == "work"

    def test_valid_none(self):
        assert validate_category(None) is None

    def test_valid_empty_string(self):
        assert validate_category("") is None

    def test_valid_preserves_spaces(self):
        assert validate_category("home work") == "home work"

    def test_valid_strips_leading_trailing(self):
        assert validate_category("  work  ") == "work"

    def test_invalid_too_long(self):
        with pytest.raises(ValueError, match="50 characters or less"):
            validate_category("x" * 51)


class TestValidateTitle:
    """Tests for title validation."""

    def test_valid_title(self):
        assert validate_title("Test task") == "Test task"

    def test_valid_strips_whitespace(self):
        assert validate_title("  Test task  ") == "Test task"

    def test_invalid_empty(self):
        with pytest.raises(ValueError, match="cannot be empty"):
            validate_title("")

    def test_invalid_whitespace_only(self):
        with pytest.raises(ValueError, match="cannot be empty"):
            validate_title("   ")

    def test_invalid_too_long(self):
        with pytest.raises(ValueError, match="200 characters or less"):
            validate_title("x" * 201)


class TestValidateDescription:
    """Tests for description validation."""

    def test_valid_description(self):
        assert validate_description("Some description") == "Some description"

    def test_valid_none(self):
        assert validate_description(None) is None

    def test_valid_empty_string(self):
        assert validate_description("") is None

    def test_valid_strips_whitespace(self):
        assert validate_description("  description  ") == "description"

    def test_invalid_too_long(self):
        with pytest.raises(ValueError, match="2000 characters or less"):
            validate_description("x" * 2001)


class TestValidateTaskId:
    """Tests for task ID validation."""

    def test_valid_positive_id(self):
        assert validate_task_id("1") == 1
        assert validate_task_id("100") == 100

    def test_invalid_zero(self):
        with pytest.raises(ValueError, match="positive integer"):
            validate_task_id("0")

    def test_invalid_negative(self):
        with pytest.raises(ValueError, match="positive integer"):
            validate_task_id("-1")

    def test_invalid_float(self):
        with pytest.raises(ValueError, match="positive integer"):
            validate_task_id("1.5")

    def test_invalid_non_numeric(self):
        with pytest.raises(ValueError, match="positive integer"):
            validate_task_id("abc")
