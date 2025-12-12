import pytest 
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

import pathlib
from datetime import datetime

target = pathlib.Path("reports/imgs")
target.mkdir(parents=True, exist_ok=True)

from pages.login_page import LoginPage

@pytest.fixture
def driver():
 
 chrome_options = Options()
 chrome_options.add_argument("--headless=new") # Para CI/CD
 chrome_options.add_argument("--no-sandbox")
 chrome_options.add_argument("--disable-dev-shm-usage")
 service = Service()
 driver = webdriver.Chrome(service=service, options=chrome_options)

 driver.implicitly_wait(5)
 yield driver
 time.sleep(1) 
 driver.quit()
 
@pytest.fixture
def login_in_driver(driver):
    LoginPage(driver).abrir_pagina()
    return driver

@pytest.fixture
def url_base():
    return "https://reqres.in/api/users"


@pytest.fixture
def header_request():
    return {"x-api-key": "reqres-free-v1"}

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item,call):
    outcome = yield

    report = outcome.get_result()
    
    if report.when in ("setup","call") and report.failed:
        driver = item.funcargs.get("driver", None)

        if driver:
            timestamp_common = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            timestamp_unix = int(time.time())
            file_name = target / f"{report.when}_{item.name}_{timestamp_unix}.png"
            driver.save_screenshot(str(file_name))
    

