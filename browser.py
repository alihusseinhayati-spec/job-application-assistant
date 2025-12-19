from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service


def start_browser():
    options = Options()
    options.add_argument("--start-maximized")

    # Use existing Chrome profile to keep logins (optional but useful)
    options.add_argument(r"--user-data-dir=C:\Users\p2764895\AppData\Local\Google\Chrome\User Data")
    options.add_argument("--profile-directory=Default")

    driver = webdriver.Chrome(options=options)
    return driver
