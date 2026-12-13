from selenium import webdriver
from selenium.webdriver.common.by import By


def test_navigation():
    driver = webdriver.Chrome()
    # Ваш код здесь
    driver.get("https://httpbin.qa-territory.online")
    initial_url = driver.current_url

    html_form_link = driver.find_element(By.LINK_TEXT, "HTML Form")
    html_form_link.click()

    assert driver.current_url == (
           "https://httpbin.qa-territory.online/forms/post")

    driver.back()

    assert driver.current_url == initial_url

    driver.quit()
