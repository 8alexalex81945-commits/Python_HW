from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_calc_slow():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(
        "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html"
    )

    driver.find_element(By.ID, "delay").clear()
    driver.find_element(By.ID, "delay").send_keys("45")
    driver.save_screenshot("Lesson_06k/screenshot/test_calc_slow_time.png")

    driver.find_element(By.XPATH, "(//span[text()='7'])").click()
    driver.find_element(By.XPATH, "(//span[text()='+'])").click()
    driver.find_element(By.XPATH, "(//span[text()='8'])").click()
    driver.find_element(By.XPATH, "(//span[text()='='])").click()
    wait = WebDriverWait(driver, 50)
    wait.until(EC.text_to_be_present_in_element(
        (By.CSS_SELECTOR, ".screen"), "15"))
    driver.save_screenshot("Lesson_06k/screenshot/test_calc_sum_num.png")

    sum_num = driver.find_element(By.CSS_SELECTOR, ".screen")
    assert sum_num.text == "15"

    driver.quit()
