from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_session_storage_auth():
    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)
    driver.get("https://gitflic.ru/")

    driver.add_cookie({
        "name": "SESSION",
        "value": "MDA5ZTBlODUtMzlkNy00MjcyLThmODUtNmQwNDExMTM4ZmRk",
        "domain": "gitflic.ru"
    })
    driver.add_cookie({"name": "cookiesAccepted",
                       "value": "true",
                       "domain": "gitflic.ru", })
    driver.refresh()

    wait.until(EC.invisibility_of_element_located((By.LINK_TEXT, "Войти")))
    driver.get("https://gitflic.ru/user/alexalex")

    url_user_1 = driver.current_url
    driver.delete_all_cookies()

    driver.get("https://gitflic.ru/")

    driver.add_cookie({
        "name": "SESSION",
        "value": "MmI4YTgwYTItYTA1NS00MWVmLWJjNTctMDQ3ZWUzMDFmMmRi",
        "domain": "gitflic.ru"
    })
    driver.add_cookie({"name": "cookiesAccepted",
                       "value": "true",
                       "domain": "gitflic.ru", })
    driver.refresh()

    wait.until(EC.invisibility_of_element_located((By.LINK_TEXT, "Войти")))
    driver.get("https://gitflic.ru/user/alexteam")

    url_user_2 = driver.current_url
    driver.delete_all_cookies()

    assert url_user_1 != url_user_2, "URL пользователей совпадают!"

    driver.quit()
