import os
import subprocess
import time

import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="session")
def app_url():
    return os.getenv("PAINT_APP_URL", "http://127.0.0.1:5000")


@pytest.fixture(scope="session", autouse=True)
def start_app_server(app_url):
    if os.getenv("PAINT_E2E_EXTERNAL_SERVER") == "1":
        yield
        return

    process = subprocess.Popen(["python", "run.py"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    time.sleep(2)
    try:
        yield
    finally:
        process.terminate()
        process.wait(timeout=5)


@pytest.fixture
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        yield page
        browser.close()
