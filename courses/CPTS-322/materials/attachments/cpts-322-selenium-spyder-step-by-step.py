# %% 1. Open Chrome and inspect the empty form
"""
Selenium Web Testing in Spyder

Purpose
    Turn a visible browser action into a test by checking its result.

How to run
    Open this file in Spyder's Editor. Keep all cells in the same IPython
    Console so they share one Chrome session. Start with Cell 1.
    Click inside a cell and choose Run > Run current cell
    (Ctrl+Enter on Windows with the default shortcuts).
    Switch to Chrome after each cell. The browser stays open until Cell 7.
    If Selenium is missing, run %pip install selenium in the console first.

Before each action, check what changes in Chrome.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait

FORM_URL = "https://www.selenium.dev/selenium/web/web-form.html"

browser = webdriver.Chrome()
browser.get(FORM_URL)
print(f"Opened page: {browser.title!r}")
print("Switch to Chrome and inspect the empty form.")


# %% 2. Locate a text field, type, and verify its value
# Purpose: Show the difference between entering text and checking the result.
# In Chrome, inspect Text input and find id="my-text-id". Close DevTools
# before running this cell.
assert browser.title == "Web form", f"Unexpected page: {browser.title!r}"

name_field = browser.find_element(By.ID, "my-text-id")
name_field.clear()
name_field.send_keys("Alex Student")

# The current value property contains what the user sees in the input.
expected_name = "Alex Student"
actual_name = name_field.get_property("value")
assert actual_name == expected_name, (
    f"Expected {expected_name!r}, but the field contained {actual_name!r}."
)
print(f"PASS: The text field contains {actual_name!r}.")


# %% 3. Verify that radio buttons are mutually exclusive
# Predict: If we select the second radio button, what happens to the first?
first_radio = browser.find_element(By.ID, "my-radio-1")
second_radio = browser.find_element(By.ID, "my-radio-2")

first_radio.click()  # Establish the starting selection for this example.
assert first_radio.is_selected() and not second_radio.is_selected()

second_radio.click()
assert second_radio.is_selected(), "The second radio should be selected."
assert not first_radio.is_selected(), "The first radio should be cleared."
print("PASS: Only the second radio button is selected.")


# %% 4. Verify that checkboxes change independently
# Predict: When both are checked, what happens if we clear only the first?
first_checkbox = browser.find_element(By.ID, "my-check-1")
second_checkbox = browser.find_element(By.ID, "my-check-2")

# Start with the first checked and the second unchecked, even on a rerun.
if not first_checkbox.is_selected():
    first_checkbox.click()
if second_checkbox.is_selected():
    second_checkbox.click()

second_checkbox.click()
assert first_checkbox.is_selected() and second_checkbox.is_selected(), (
    "Both checkboxes should be checked at the same time."
)

first_checkbox.click()
assert not first_checkbox.is_selected(), "The first checkbox should be cleared."
assert second_checkbox.is_selected(), "The second checkbox should stay checked."
print("PASS: Clearing one checkbox leaves the other checked.")


# %% 5. Choose and verify a dropdown option
# Purpose: Use Selenium's Select helper for a native HTML <select> element.
dropdown = Select(browser.find_element(By.NAME, "my-select"))
dropdown.select_by_visible_text("Two")

actual_choice = dropdown.first_selected_option.text
assert actual_choice == "Two", f"Unexpected dropdown selection: {actual_choice!r}."
print(f"PASS: The dropdown shows {actual_choice!r}.")


# %% 6. Submit the form and wait for the confirmation
# Given the practice form, when the user submits it, then it displays
# the confirmation "Received!".
browser.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

# The wait checks whether the result becomes visible within 10 seconds.
confirmation = WebDriverWait(browser, 10).until(
    EC.visibility_of_element_located((By.ID, "message"))
)
# The assertion checks what the visible confirmation actually says.
assert confirmation.text == "Received!", (
    f"Unexpected confirmation: {confirmation.text!r}."
)
print("PASS: The form displayed 'Received!'.")
print("Switch to Chrome to see the confirmation before running Cell 7.")


# %% 7. Close Chrome
# The open session is yours to inspect until you run this cell.
browser.quit()
print("Chrome closed.")

# Classroom exercise
# In Cell 2, change only the text sent to the field to "Taylor Student".
# Predict what Chrome shows and why the assertion fails. Then restore
# "Alex Student". Run Cell 1 again first if you already closed Chrome,
# or run browser.get(FORM_URL) if Chrome is on the confirmation page.
