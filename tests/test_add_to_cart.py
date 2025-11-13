import pytest
import time
from selenium.webdriver.common.by import By
from pages.login_page import LoginPage
from pytest_html import extras


def test_add_item_to_cart(driver):
    """Verify that an item can be added to the cart and is displayed properly."""

    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    # Add item to cart
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()

    # Go to cart page
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    # Get all cart item names
    cart_items = driver.find_elements(By.CLASS_NAME, "inventory_item_name")
    cart_item_names = [item.text for item in cart_items]

    # ✅ Print to console (pytest will show this)
    print("\nItems currently in the cart:")
    for name in cart_item_names:
        print(f" - {name}")

    # ✅ Save screenshot of the cart page
    screenshot_path = f"reports/{time.strftime('%H%M%S')}_cart.png"
    driver.save_screenshot(screenshot_path)

    # ✅ Attach screenshot to HTML report
    extra = getattr(pytest, "extra", [])
    extra.append(extras.png(screenshot_path, "Cart Screenshot"))
    pytest.extra = extra

    # ✅ Ensure that the expected item is present
    assert "Sauce Labs Backpack" in cart_item_names, "Sauce Labs Backpack not found in cart!"
