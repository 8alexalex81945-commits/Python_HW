from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_shopping():
    driver = webdriver.Firefox()
    driver.maximize_window()
    driver.get("https://www.saucedemo.com/")

    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    wait = WebDriverWait(driver, 10)

    wait.until(EC.element_to_be_clickable(
        (By.ID, "add-to-cart-sauce-labs-backpack"))).click()
    driver.find_element(By.ID, "add-to-cart-sauce-labs-bolt-t-shirt").click()
    driver.find_element(By.ID, "add-to-cart-sauce-labs-onesie").click()
    badge = driver.find_element(By.CSS_SELECTOR, ".shopping_cart_badge").text
    assert badge == "3"

    driver.find_element(By.CSS_SELECTOR, ".shopping_cart_link").click()
    driver.save_screenshot("Lesson_06k/screenshot/test_03_shop_cart.png")
    wait.until(EC.element_to_be_clickable(
        (By.CSS_SELECTOR, ".checkout_button"))).click()

    driver.find_element(By.ID, "first-name").send_keys('Alex')
    driver.find_element(By.ID, "last-name").send_keys('Petrakov')
    driver.find_element(By.ID, "postal-code").send_keys('307100')
    driver.find_element(By.CSS_SELECTOR, ".submit-button").click()

    summary_total = wait.until(EC.visibility_of_element_located(
        (By.CSS_SELECTOR, ".summary_total_label"))).text

    driver.quit()

    assert "$58.29" in summary_total
