from __future__ import annotations

import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from pages.tables_page import TablesPage

TEXT_COLUMNS = ["Last Name", "First Name", "Email", "Web Site"]


@pytest.fixture
def tables(driver: WebDriver, base_url: str) -> TablesPage:
    page = TablesPage(driver, base_url)
    page.open()
    return page


@pytest.mark.parametrize("column", TEXT_COLUMNS)
def test_text_column_sorts_ascending_then_descending(tables: TablesPage, column: str) -> None:
    tables.sort_by(column)
    tables.wait.until(lambda _: "headerSortDown" in tables.header_class(column))
    ascending = tables.column_values(column)
    assert ascending == sorted(ascending, key=str.lower)

    tables.sort_by(column)
    tables.wait.until(lambda _: "headerSortUp" in tables.header_class(column))
    descending = tables.column_values(column)
    assert descending == sorted(descending, key=str.lower, reverse=True)


def test_due_column_sorts_numerically(tables: TablesPage) -> None:
    before = sorted(tables.dues())
    tables.sort_by("Due")
    tables.wait.until(lambda _: "headerSortDown" in tables.header_class("Due"))
    after = tables.dues()
    assert after == before
    assert len(after) == 4


def test_sorting_keeps_rows_intact(tables: TablesPage) -> None:
    """Sorting must reorder rows, not lose or alter any value."""
    original = {c: sorted(tables.column_values(c)) for c in TEXT_COLUMNS}
    tables.sort_by("Email")
    tables.wait.until(lambda _: "headerSortDown" in tables.header_class("Email"))
    assert {c: sorted(tables.column_values(c)) for c in TEXT_COLUMNS} == original
