from __future__ import annotations

from decimal import Decimal

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class TablesPage(BasePage):
    path = "/tables"
    TABLE = "#table1"

    def _header(self, name: str) -> tuple[str, str]:
        return (By.XPATH, f"//table[@id='table1']//th[normalize-space()='{name}']")

    def sort_by(self, column: str) -> None:
        self.click(self._header(column))

    def header_class(self, column: str) -> str:
        return self.visible(self._header(column)).get_attribute("class") or ""

    def column_values(self, column: str) -> list[str]:
        headers = [h.text.strip() for h in self.present_all((By.CSS_SELECTOR, f"{self.TABLE} th"))]
        position = headers.index(column) + 1
        cells = self.present_all(
            (By.CSS_SELECTOR, f"{self.TABLE} tbody tr td:nth-child({position})")
        )
        return [cell.text.strip() for cell in cells]

    def dues(self) -> list[Decimal]:
        """Dues parsed to numbers, so that '$50.00' sorts after '$5.00' like a human expects."""
        return [Decimal(v.replace("$", "")) for v in self.column_values("Due")]
