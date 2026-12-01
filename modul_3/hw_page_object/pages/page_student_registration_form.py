import os

from selenium.webdriver.common.by import By
from modul_3.hw_page_object.pages.page_common import CommonPage
from modul_3.hw_page_object.elements.calendar_component import CalendarComponent

class StudentRegistrationForm(CommonPage):

    FORM_TITLE = (By.XPATH, "/html/body/main/section/h1")
    FORM_SUB_TITLE  = (By.XPATH, "/html/body/main/section/div/p")
    BANNER_BUTTON = (By.XPATH, "//div[@id='fixedban']//button[@aria-label='Close']")
    FIRST_NAME = (By.ID, "firstName")
    LAST_NAME = (By.ID, "lastName")
    EMAIL = (By.ID, "userEmail")
    RADIOBUTTON_LABEL = (By.XPATH, "//div[@id='genterWrapper']//input[@value='{}']")
    MOBILE_NUMBER = (By.ID, "userNumber")
    SUBJECTS_INPUT = (By.ID, "subjectsInput")
    HOBBY_CHECKBOX_LABEL = (By.XPATH, "//label[normalize-space()='{}']")
    UPLOAD_INPUT = (By.ID, "uploadPicture")
    CURRENT_ADDRESS = (By.ID, "currentAddress")
    STATE_DROPDOWN = (By.ID, "state")
    CITY_DROPDOWN = (By.ID, "city")
    DROPDOWN_OPTION = (By.XPATH, "//div[@class='state-city-option'][normalize-space()='{}']")
    SUBMIT_BUTTON   = (By.ID, "submit")
    MODAL_TITLE = (By.ID, "example-modal-sizes-title-lg")
    RESULT_TABLE = (By.CLASS_NAME, "table-responsive")
    RESULT_TABLE_ROWS = (By.CSS_SELECTOR, ".table-responsive tbody tr")
    RESULT_FORM_ERROR = (By.ID, "formError")


    def __init__(self, wd, url):
        super().__init__(wd, url)
        self.calendar = CalendarComponent(wd)

    def close_banner(self):
        self.elements.element_click(self.BANNER_BUTTON)

    def set_hobbies(self, hobbies):
        for hobby in hobbies:
            self.elements.change_checkbox_value(self.HOBBY_CHECKBOX_LABEL, hobby)

    def set_subjects(self, subjects):
        for subject in subjects:
            self.elements.set_chips_input(self.SUBJECTS_INPUT, subject)

    def _create_tmp_file(self, file_name: str) -> str:
        file_path = os.path.abspath(file_name)
        with open(file_path, 'w') as file:
            file.write("Test")
        return file_path

    def upload_file_picture(self, file_name: str) -> str:
        file_path = self._create_tmp_file(file_name)
        self.elements.upload_file(self.UPLOAD_INPUT, file_path)
        return file_path

    def fill_required_fields_student_registration(self, first_name, last_name, user_email, gender, mobile_number):
        self.elements.change_input_value(self.FIRST_NAME, first_name)
        self.elements.change_input_value(self.LAST_NAME, last_name)
        self.elements.change_input_value(self.EMAIL, user_email)
        self.elements.change_radiobutton_value(self.RADIOBUTTON_LABEL, gender)
        self.elements.change_input_value(self.MOBILE_NUMBER, mobile_number)

    def fill_in_form(self, first_name, last_name, user_email, gender, mobile_number, birth_day, file_name, subjects, hobbies, current_address, state, city):
        self.fill_required_fields_student_registration(first_name, last_name, user_email, gender, mobile_number)
        self.calendar.select_date(birth_day)
        self.set_subjects(subjects)
        self.set_hobbies(hobbies)
        self.upload_file_picture(file_name)
        self.elements.change_input_value(self.CURRENT_ADDRESS, current_address)
        self.elements.set_dropdown_value(self.STATE_DROPDOWN, self.DROPDOWN_OPTION, state)
        self.elements.set_dropdown_value(self.CITY_DROPDOWN, self.DROPDOWN_OPTION, city)

    def submit_button_click(self):
        submit_button = self.wait.wait_clickable_element(self.SUBMIT_BUTTON)
        self.wd.execute_script("arguments[0].scrollIntoView();", submit_button)
        self.elements.element_click(self.SUBMIT_BUTTON)

    def get_modal_title(self) -> str:
        return self.wait.wait_visibility_element(self.MODAL_TITLE).text

    def get_form_error(self) -> str:
        return self.wait.wait_visibility_element(self.RESULT_FORM_ERROR).text

    def get_result_table_data(self) -> dict[str, str]:
        self.wait.wait_visibility_element(self.RESULT_TABLE)
        rows = self.wd.find_elements(*self.RESULT_TABLE_ROWS)

        result_data = {}
        for row in rows:
            cells = row.find_elements(By.TAG_NAME, "td")
            if len(cells) == 2:
                label = cells[0].text.strip()
                value = cells[1].text.strip()
                result_data[label] = value
        return result_data
