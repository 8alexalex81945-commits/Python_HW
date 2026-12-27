from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_session_form():
    driver = webdriver.Edge()
    driver.maximize_window()
    driver.get(
        "https://bonigarcia.dev/selenium-webdriver-java/data-types.html"
    )

    driver.find_element(By.NAME, "first-name").send_keys("Иван")
    driver.find_element(By.NAME, "last-name").send_keys("Петров")
    driver.find_element(By.NAME, "address").send_keys("Ленина, 55-3")
    driver.find_element(By.NAME, "e-mail").send_keys("test@skypro.com")
    driver.find_element(By.NAME, "phone").send_keys("+7985899998787")
    driver.find_element(By.NAME, "zip-code")
    driver.find_element(By.NAME, "city").send_keys("Москва")
    driver.find_element(By.NAME, "country").send_keys("Россия")
    driver.find_element(By.NAME, "job-position").send_keys("QA")
    driver.find_element(By.NAME, "company").send_keys("SkyPro")

    wait = WebDriverWait(driver, 10)
    submit_btn = driver.find_element(By.CLASS_NAME, "btn")
    submit_btn.click()

    wait = WebDriverWait(driver, 10)
    wait.until(EC.url_contains("data-types-submitted"))
    driver.save_screenshot("Lesson_06k/screenshot/test_session_form.png")

    wait.until(EC.presence_of_element_located((By.ID, "zip-code")))
    zip_code_element = driver.find_element(By.ID, "zip-code")
    assert "alert-danger" in zip_code_element.get_attribute("class"), \
        "Поле Zip code не подсвечено красным !"

    filled_fields = {
        "first-name": "Иван",
        "last-name": "Петров",
        "address": "Ленина, 55-3",
        "e-mail": "test@skypro.com",
        "phone": "+7985899998787",
        "city": "Москва",
        "country": "Россия",
        "job-position": "QA",
        "company": "SkyPro"
    }

    for field_id, expected_text in filled_fields.items():
        element = driver.find_element(By.ID, field_id)
        assert "alert-success" in element.get_attribute("class"), \
            f"Поле {field_id} не подсвечено зеленым!"
        assert element.text == expected_text, \
            (f"Для поля {field_id} ожидалось '{expected_text}',"
             f" получено '{element.text}'")

    driver.quit()
