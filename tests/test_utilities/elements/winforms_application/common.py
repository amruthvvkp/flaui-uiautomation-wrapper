"""This contains common abstracts of element map classes for all the control pages of the WPF test application."""

from abc import ABC

from flaui.core.automation_elements import AutomationElement, Tab, Window
from pydantic_settings import BaseSettings


def tab_page(tab: Tab, index: int) -> AutomationElement:
    """Select a tab page and return the element that holds its controls.

    Where the controls sit depends on what the process did before (GH-174). When only UIA3 has been used,
    they are in a ``Pane`` next to an empty ``TabItem``. Once UIA2 has been used, its client-side proxies
    put them inside the ``TabItem``.

    :param tab: The tab control.
    :param index: Zero-based index of the page.
    :return: The page's ``Pane`` when there is one, otherwise its ``TabItem``.
    """
    if tab.selected_tab_item_index != index:
        tab.select_tab_item(index, post_wait=True)
    panes = tab.find_all_children(condition=tab.condition_factory.by_automation_id(f"tabPage{index + 1}"))
    return panes[0] if panes else tab.tab_items[index]


class AbstractControlCollection(BaseSettings, ABC):
    """This abstract class is used to store the element locators for the WPF application."""

    main_window: Window

    @property
    def _cf(self):
        """Returns the condition factory for the Simple Controls.

        :return: The condition factory for the Simple Controls.
        """
        return self.main_window.condition_factory
