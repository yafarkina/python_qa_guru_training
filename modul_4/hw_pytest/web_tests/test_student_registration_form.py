import os
import pytest
from selenium import webdriver
from modul_4.hw_pytest.pages.page_student_registration_form import StudentRegistrationForm

url = "https://qa-guru.github.io/one-page-form/automation-practice-form.html"
pytestmark = [pytest.mark.webtest, pytest.mark.registration]

@pytest.mark.smoke
def test_valid_required_fields_form():
    wd = webdriver.Chrome()
    first_name = 'Иван'
    last_name = 'Петров'
    user_email = 'ivan.petrov@example.com'
    gender = 'Male'
    mobile_number = '9991234567'

    try:
        page = StudentRegistrationForm(wd, url)
        page.open()
        page.close_banner()
        page.fill_required_fields_student_registration(first_name, last_name, user_email, gender, mobile_number)
        page.submit_button_click()

        assert page.get_modal_title() == "Thanks for submitting the form"

        results = page.get_result_table_data()
        assert results["Student Name"] == f"{first_name} {last_name}"
        assert results["Student Email"] == user_email
        assert results["Gender"] == gender
        assert results["Mobile"] == mobile_number

    finally:
        page.tear_down()


@pytest.mark.regression
def test_empty_fields_form():
    wd = webdriver.Chrome()

    try:
        page = StudentRegistrationForm(wd, url)
        page.open()
        page.close_banner()
        page.submit_button_click()
        assert page.get_form_error() == "Please fill required fields and enter a valid 10-digit mobile number."

    finally:
        page.tear_down()


@pytest.mark.regression
def test_valid_fill_in_form():
    wd = webdriver.Chrome()
    first_name = 'Иван'
    last_name = 'Петров'
    user_email = 'ivan.petrov@example.com'
    gender = 'Male'
    mobile_number = '9991234567'
    birth_day = ("1995", "11", "25")
    file_name = 'test_file.jpg'
    subjects = ("Maths", "English")
   # hobbies = ["Sports", "Music"]
    hobbies = ["Sports", "Reading", "Music"]
    #hobbies = ["Music"]
    current_address = "г. Санкт-Петербург, ул. Невский проспект, д 101"
    state = "NCR"
    city = "Noida"

    try:
        page = StudentRegistrationForm(wd, url)
        page.open()
        page.close_banner()
        page.fill_in_form(first_name, last_name, user_email, gender, mobile_number, birth_day, file_name, subjects, hobbies, current_address, state, city)
        page.submit_button_click()

        assert page.get_modal_title() == "Thanks for submitting the form"

        results = page.get_result_table_data()
        assert results["Student Name"] == f"{first_name} {last_name}"
        assert results["Student Email"] == user_email
        assert results["Gender"] == gender
        assert results["Mobile"] == mobile_number
        assert results["Date of Birth"] == "25 Dec 1995"
        assert results["Subjects"] == ", ".join(subjects)
        assert results["Hobbies"] == ", ".join(hobbies)
        assert results["Picture"] == file_name
        assert results["Address"] == current_address
        assert results["State and City"] == f"{state} {city}"

    finally:
        if os.path.exists(os.path.abspath(file_name)):
            os.remove(os.path.abspath(file_name))
        page.tear_down()
