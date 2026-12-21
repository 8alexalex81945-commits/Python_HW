from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_dynamic_loading():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 10)
    driver.maximize_window()
    driver.get("https://the-internet.herokuapp.com/dynamic_loading/2")

    # 2. Найдите и нажмите на кнопку "Start"
    start_btn = driver.find_element(By.XPATH, "//button[text()='Start']")
    start_btn.click()

    # 3. Дождитесь появления текста "Hello World!"
    wait.until(
        EC.text_to_be_present_in_element((
            By.CSS_SELECTOR, "#finish h4"), 'Hello World!')
    )
    dynamic_loading = driver.find_element(By.CSS_SELECTOR, "#finish h4")

    # 4. Сделайте скриншот страницы
    driver.save_screenshot("lesson_06/screenshot/dynamic_loading.png")

    # 5. Проверьте, что появившийся текст равен "Hello World!"
    assert dynamic_loading.text == "Hello World!", (
        "Сообщение 'Hello World!' не появилось",
    )

    driver.quit()
