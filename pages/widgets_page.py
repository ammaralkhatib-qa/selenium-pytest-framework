"""Small pages with simple widgets: checkboxes, dropdown, hovers, upload, drag and drop."""

from __future__ import annotations

from pathlib import Path

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class CheckboxesPage(BasePage):
    path = "/checkboxes"
    BOXES = (By.CSS_SELECTOR, "#checkboxes input[type='checkbox']")

    def states(self) -> list[bool]:
        return [box.is_selected() for box in self.present_all(self.BOXES)]

    def set_state(self, index: int, checked: bool) -> None:
        box = self.present_all(self.BOXES)[index]
        if box.is_selected() != checked:
            box.click()


class DropdownPage(BasePage):
    path = "/dropdown"
    SELECT = (By.ID, "dropdown")

    def _select(self) -> Select:
        return Select(self.visible(self.SELECT))

    def choose(self, label: str) -> None:
        self._select().select_by_visible_text(label)

    def selected(self) -> str:
        return self._select().first_selected_option.text

    def options(self) -> list[str]:
        return [option.text for option in self._select().options]


class HoversPage(BasePage):
    path = "/hovers"
    FIGURES = (By.CSS_SELECTOR, ".figure")
    CAPTION = (By.CSS_SELECTOR, ".figcaption h5")
    PROFILE_LINK = (By.CSS_SELECTOR, ".figcaption a")

    def hover_user(self, index: int) -> str:
        figure = self.present_all(self.FIGURES)[index]
        ActionChains(self.driver).move_to_element(figure).perform()
        caption = self.wait.until(lambda _: figure.find_element(*self.CAPTION))
        self.wait.until(ec.visibility_of(caption))
        return caption.text

    def profile_link_of(self, index: int) -> str:
        return (
            self.present_all(self.FIGURES)[index]
            .find_element(*self.PROFILE_LINK)
            .get_attribute("href")
            or ""
        )


class UploadPage(BasePage):
    path = "/upload"
    INPUT = (By.ID, "file-upload")
    SUBMIT = (By.ID, "file-submit")
    UPLOADED = (By.ID, "uploaded-files")

    def upload(self, file: Path) -> str:
        self.present_all(self.INPUT)[0].send_keys(str(file.resolve()))
        self.click(self.SUBMIT)
        return self.text_of(self.UPLOADED)


class DragAndDropPage(BasePage):
    path = "/drag_and_drop"
    COLUMN_A = (By.ID, "column-a")
    COLUMN_B = (By.ID, "column-b")
    HEADERS = (By.CSS_SELECTOR, ".column header")

    # The page uses HTML5 drag events, which WebDriver's native drag does not fire,
    # so the events are dispatched with a DataTransfer object instead.
    _DND_SCRIPT = """
    const [source, target] = arguments;
    const data = new DataTransfer();
    const fire = (el, type) => el.dispatchEvent(
        new DragEvent(type, {bubbles: true, cancelable: true, dataTransfer: data}));
    fire(source, 'dragstart'); fire(target, 'dragenter'); fire(target, 'dragover');
    fire(target, 'drop'); fire(source, 'dragend');
    """

    def headers(self) -> list[str]:
        return [h.text for h in self.present_all(self.HEADERS)]

    def drag_a_onto_b(self) -> None:
        self.driver.execute_script(
            self._DND_SCRIPT, self.visible(self.COLUMN_A), self.visible(self.COLUMN_B)
        )
