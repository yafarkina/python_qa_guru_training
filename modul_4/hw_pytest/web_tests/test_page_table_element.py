import time

import pytest
from selenium import webdriver
from modul_4.hw_pytest.pages.page_table_element import DataTablesPage

url = "https://the-internet.herokuapp.com/tables"
pytestmark = pytest.mark.webtest


@pytest.mark.smoke
def test_table_data_and_cells():
    wd = webdriver.Chrome()
    try:
        page = DataTablesPage(wd, url)
        page.open()

        headers = page.table1.get_headers()
        first_row = page.table1.get_row_data(0)
        cell_by_index = page.table1.get_cell_value(row_index=2, column_index=3)
        cell_by_name = page.table1.get_cell_by_column_name(row_index=2, column_name="Due")

        assert "Last Name" in headers, "Заголовок 'Last Name' не найден"
        assert "Smith" in first_row, "Фамилия 'Smith' должна быть в первой строке"
        assert cell_by_index == "$100.00", f"Ожидалось $100.00, но получено {cell_by_index}"
        assert cell_by_name == "$100.00", f"Ожидалось $100.00, но получено {cell_by_name}"
    finally:
        page.tear_down()


@pytest.mark.regression
def test_table_sorting_and_actions():
    wd = webdriver.Chrome()
    try:
        page = DataTablesPage(wd, url)
        page.open()

        # Проверка сортировки по столбцу Last Name во второй таблице
        page.table2.sort_by_column("Last Name")
        last_names = page.table2.get_column_values("Last Name")
        assert last_names == sorted(last_names), f"Таблица не отсортирована: {last_names}"

        # Проверка клика по кнопке edit в 3-й строке (индекс 2)
        page.table2.click_row_action(row_index=2, action_name="edit")
        assert "#edit" in wd.current_url, "URL не изменился после клика по 'edit'"

    finally:
        page.tear_down()



