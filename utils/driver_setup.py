import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

def get_driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    # Comment out headless if you want to visually watch it
    # options.add_argument("--headless=new")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    
    # Increase implicit wait (for element find actions)
    driver.implicitly_wait(5)
    
    # Add artificial slowdown using execute_script
    driver.execute_script("window.scrollTo(0, 0);")
    return driver

def slow_down(seconds=1.5):
    """Helper function to pause test flow."""
    time.sleep(seconds)
