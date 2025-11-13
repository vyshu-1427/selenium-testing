from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def test_valid_login(driver, extra):
    """Verify valid login functionality on SauceDemo"""
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    assert "Swag Labs" in driver.title
    assert inventory_page.get_title() == "Products"
