import pytest
import time
from pytest_html import extras
from utils.driver_setup import get_driver


@pytest.fixture
def driver(request):
    """Setup and teardown for WebDriver."""
    driver = get_driver()
    yield driver
    driver.quit()


# ---------- Customize HTML report title ----------
@pytest.hookimpl(optionalhook=True)
def pytest_html_report_title(report):
    report.title = "Selenium Web Test Automation Report"


# ---------- Add project summary info at the top ----------
@pytest.hookimpl(optionalhook=True)
def pytest_html_results_summary(prefix, summary, postfix):
    prefix.extend([
        f"Project: Selenium Web Testing",
        f"Tester: Your Name",
        f"Environment: QA",
        f"Execution Time: {time.strftime('%Y-%m-%d %H:%M:%S')}"
    ])


# ---------- Add a Description column to the report ----------
@pytest.hookimpl(optionalhook=True)
def pytest_html_results_table_header(cells):
    cells.insert(2, "Description")


@pytest.hookimpl(optionalhook=True)
def pytest_html_results_table_row(report, cells):
    cells.insert(2, getattr(report, "description", "No description provided"))


# ---------- Hook: Capture screenshots & add test descriptions ----------
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Attach function docstring as description and capture screenshots on failure.
    """
    outcome = yield
    report = outcome.get_result()

    # Add test description from docstring
    report.description = str(item.function.__doc__) or "No description provided."

    # Capture screenshot on failure
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver", None)
        if driver:
            screenshot_path = f"reports/{item.name}_failed.png"
            driver.save_screenshot(screenshot_path)
            extra = getattr(report, "extra", [])
            extra.append(extras.png(screenshot_path, "Failure Screenshot"))
            report.extra = extra
