from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By


def test_form_submission():
    driver = webdriver.Chrome()
    driver.get("https://httpbin.qa-territory.online/forms/post")

    # Ваш код здесь
    name_input = driver.find_element(By.NAME, "custname")
    name_input.send_keys("Петраков Алексей")

    submit_btn = driver.find_element(By.XPATH, "//button[text()='Submit']")
    submit_btn.click()

    sleep(3)
    assert driver.current_url == (
        "https://httpbin.qa-territory.online/forms/post/submitted")

    driver.quit()
