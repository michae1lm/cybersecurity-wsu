"""Serve the activity and run its predefined Selenium examples locally."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import json
import subprocess
import sys
import threading
from urllib.parse import urlsplit
import webbrowser

HOST = "127.0.0.1:8765"
URL = f"http://{HOST}"
HTML = Path(__file__).with_name("CptS_322_Selenium_Python_Activity.html")
CASES = ['from selenium import webdriver\nfrom selenium.webdriver.common.by import By\nfrom selenium.webdriver.support.ui import Select, WebDriverWait\nfrom selenium.webdriver.support import expected_conditions as EC\n\nwith webdriver.Chrome() as driver:\n    driver.get("http://127.0.0.1:8765/?practice=1")\n    wait = WebDriverWait(driver, 5)\n\n    driver.find_element(By.ID, "email").send_keys("student@example.test")\n    driver.find_element(By.ID, "password").send_keys("DemoPass123")\n    driver.find_element(By.ID, "login-submit").click()\n\n    dashboard = wait.until(EC.visibility_of_element_located((By.ID, "dashboard")))\n    assert dashboard.text == "Welcome, student!", dashboard.text\n    print("PASS — the dashboard appeared with the expected greeting.")\n', 'from selenium import webdriver\nfrom selenium.webdriver.common.by import By\nfrom selenium.webdriver.support.ui import Select, WebDriverWait\nfrom selenium.webdriver.support import expected_conditions as EC\n\nwith webdriver.Chrome() as driver:\n    driver.get("http://127.0.0.1:8765/?practice=1")\n    wait = WebDriverWait(driver, 5)\n\n    driver.find_element(By.ID, "email").send_keys("student@example.test")\n    driver.find_element(By.ID, "password").send_keys("WrongPass123")\n    driver.find_element(By.ID, "login-submit").click()\n\n    error = wait.until(EC.visibility_of_element_located((By.ID, "login-error")))\n    assert error.text == "Invalid email or password.", error.text\n    assert not driver.find_element(By.ID, "dashboard").is_displayed()\n    print("PASS — the error appeared and the dashboard stayed hidden.")\n', 'from selenium import webdriver\nfrom selenium.webdriver.common.by import By\nfrom selenium.webdriver.support.ui import Select, WebDriverWait\nfrom selenium.webdriver.support import expected_conditions as EC\n\nwith webdriver.Chrome() as driver:\n    driver.get("http://127.0.0.1:8765/?practice=1")\n    wait = WebDriverWait(driver, 5)\n\n    name = driver.find_element(By.ID, "full-name")\n    name.send_keys("Alex")\n    name.clear()\n    name.send_keys("Alex Rivera")\n    assert name.get_property("value") == "Alex Rivera"\n\n    driver.find_element(By.ID, "notes").send_keys("First workshop")\n    updates = driver.find_element(By.ID, "updates")\n    if not updates.is_selected():\n        updates.click()\n    assert updates.is_selected()\n\n    driver.find_element(By.ID, "online").click()\n    assert driver.find_element(By.ID, "online").is_selected()\n    assert not driver.find_element(By.ID, "in-person").is_selected()\n\n    track = Select(driver.find_element(By.ID, "track"))\n    track.select_by_visible_text("Software")\n    assert track.first_selected_option.text == "Software"\n\n    driver.find_element(By.ID, "register-submit").click()\n    result = wait.until(EC.visibility_of_element_located((By.ID, "registration-result")))\n    expected = "Registered Alex Rivera | Online | Software | Updates: yes | First workshop"\n    assert result.text == expected, result.text\n    print("PASS — the confirmation includes the submitted choices.")\n', 'from selenium import webdriver\nfrom selenium.webdriver.common.by import By\nfrom selenium.webdriver.support.ui import Select, WebDriverWait\nfrom selenium.webdriver.support import expected_conditions as EC\n\nwith webdriver.Chrome() as driver:\n    driver.get("http://127.0.0.1:8765/?practice=1")\n    wait = WebDriverWait(driver, 5)\n\n    driver.find_element(By.ID, "register-submit").click()\n\n    error = driver.find_element(By.ID, "registration-error")\n    assert error.is_displayed()\n    assert error.text == "Name is required.", error.text\n    assert not driver.find_element(By.ID, "registration-result").is_displayed()\n    print("PASS — a blank name was rejected.")\n', 'from selenium import webdriver\nfrom selenium.webdriver.common.by import By\nfrom selenium.webdriver.support.ui import Select, WebDriverWait\nfrom selenium.webdriver.support import expected_conditions as EC\n\nwith webdriver.Chrome() as driver:\n    driver.get("http://127.0.0.1:8765/?practice=1")\n    wait = WebDriverWait(driver, 5)\n\n    driver.find_element(By.ID, "email").send_keys("student@example.test")\n    driver.find_element(By.ID, "password").send_keys("DemoPass123")\n    driver.find_element(By.ID, "login-submit").click()\n\n    greeting = wait.until(EC.visibility_of_element_located((By.ID, "dashboard")))\n    # This expected value is deliberately incorrect.\n    assert greeting.text == "Welcome, admin!", f"Actual greeting: {greeting.text}"\n', 'from selenium import webdriver\nfrom selenium.webdriver.common.by import By\nfrom selenium.webdriver.support.ui import Select, WebDriverWait\nfrom selenium.webdriver.support import expected_conditions as EC\n\nwith webdriver.Chrome() as driver:\n    driver.get("http://127.0.0.1:8765/?practice=1")\n    wait = WebDriverWait(driver, 5)\n\n    actual = driver.title\n    expected = "CptS 322 | Web Testing with Python and Selenium"\n    assert actual == expected, f"Expected {expected!r}; got {actual!r}"\n    print(f"PASS — opened the practice page: {actual}")\n', 'from selenium import webdriver\nfrom selenium.webdriver.common.by import By\nfrom selenium.webdriver.support.ui import Select, WebDriverWait\nfrom selenium.webdriver.support import expected_conditions as EC\n\nwith webdriver.Chrome() as driver:\n    driver.get("http://127.0.0.1:8765/?practice=1")\n    wait = WebDriverWait(driver, 5)\n\n    field = driver.find_element(By.ID, "full-name")\n    field.send_keys("Alex")\n    actual = field.get_property("value")\n    assert actual == "Alex", f"Expected Alex; got {actual!r}"\n    print(f"PASS — the text box contains {actual!r}.")\n', 'from selenium import webdriver\nfrom selenium.webdriver.common.by import By\nfrom selenium.webdriver.support.ui import Select, WebDriverWait\nfrom selenium.webdriver.support import expected_conditions as EC\n\nwith webdriver.Chrome() as driver:\n    driver.get("http://127.0.0.1:8765/?practice=1")\n    wait = WebDriverWait(driver, 5)\n\n    in_person = driver.find_element(By.ID, "in-person")\n    online = driver.find_element(By.ID, "online")\n    assert in_person.is_selected(), "In person should be the default"\n    online.click()\n    assert online.is_selected(), "Online should now be selected"\n    assert not in_person.is_selected(), "In person should clear automatically"\n    group = driver.find_elements(By.CSS_SELECTOR, \'input[name="attendance"]\')\n    assert sum(option.is_selected() for option in group) == 1\n    print("PASS — switching to Online leaves exactly one selected option.")\n', 'from selenium import webdriver\nfrom selenium.webdriver.common.by import By\nfrom selenium.webdriver.support.ui import Select, WebDriverWait\nfrom selenium.webdriver.support import expected_conditions as EC\n\nwith webdriver.Chrome() as driver:\n    driver.get("http://127.0.0.1:8765/?practice=1")\n    wait = WebDriverWait(driver, 5)\n\n    updates = driver.find_element(By.ID, "updates")\n    reminders = driver.find_element(By.ID, "reminders")\n    assert not updates.is_selected()\n    assert not reminders.is_selected()\n    updates.click()\n    reminders.click()\n    assert updates.is_selected() and reminders.is_selected()\n    updates.click()\n    assert not updates.is_selected() and reminders.is_selected()\n    print("PASS — turning off updates leaves reminders on.")\n', 'from selenium import webdriver\nfrom selenium.webdriver.common.by import By\nfrom selenium.webdriver.support.ui import Select, WebDriverWait\nfrom selenium.webdriver.support import expected_conditions as EC\n\nwith webdriver.Chrome() as driver:\n    driver.get("http://127.0.0.1:8765/?practice=1")\n    wait = WebDriverWait(driver, 5)\n\n    track = Select(driver.find_element(By.ID, "track"))\n    assert track.first_selected_option.text == "General"\n    assert [option.text for option in track.options] == ["General", "Software", "Data"]\n    track.select_by_visible_text("Data")\n    assert track.first_selected_option.text == "Data"\n    print("PASS — the available options and selected track are correct.")\n', 'from selenium import webdriver\nfrom selenium.webdriver.common.by import By\nfrom selenium.webdriver.support.ui import Select, WebDriverWait\nfrom selenium.webdriver.support import expected_conditions as EC\n\nwith webdriver.Chrome() as driver:\n    driver.get("http://127.0.0.1:8765/?practice=1")\n    wait = WebDriverWait(driver, 5)\n\n    button = driver.find_element(By.ID, "continue-button")\n    assert not button.is_enabled(), "Continue should start disabled"\n    driver.find_element(By.ID, "accept-rules").click()\n    wait.until(EC.element_to_be_clickable((By.ID, "continue-button"))).click()\n    result = wait.until(EC.visibility_of_element_located((By.ID, "rules-result")))\n    assert result.text == "Ready to continue."\n    print("PASS — accepting the rules enables Continue.")\n', 'from selenium import webdriver\nfrom selenium.webdriver.common.by import By\nfrom selenium.webdriver.support.ui import Select, WebDriverWait\nfrom selenium.webdriver.support import expected_conditions as EC\n\nwith webdriver.Chrome() as driver:\n    driver.get("http://127.0.0.1:8765/?practice=1")\n    wait = WebDriverWait(driver, 5)\n\n    query = driver.find_element(By.ID, "workshop-query")\n    query.send_keys("data")\n    driver.find_element(By.ID, "search-button").click()\n    rows = driver.find_elements(By.CSS_SELECTOR, "#workshop-results li")\n    assert [row.text for row in rows] == ["Data Visualization"]\n    query.clear()\n    query.send_keys("xyz")\n    driver.find_element(By.ID, "search-button").click()\n    assert driver.find_elements(By.CSS_SELECTOR, "#workshop-results li") == []\n    assert driver.find_element(By.ID, "no-workshops").text == "No workshops found."\n    print("PASS — matching results and the empty state are correct.")\n']
run_lock = threading.Lock()


class ActivityHandler(BaseHTTPRequestHandler):
    def respond(self, status, content, content_type):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(content)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(content)

    def do_GET(self):
        if self.headers.get("Host") != HOST or urlsplit(self.path).path != "/":
            self.send_error(404)
            return
        self.respond(200, HTML.read_bytes(), "text/html; charset=utf-8")

    def do_POST(self):
        if (self.headers.get("Host") != HOST or self.headers.get("Origin") != URL
                or self.headers.get("X-Selenium-Activity") != "run"):
            self.send_error(403)
            return
        index = self.path.removeprefix("/run/")
        if self.path not in {f"/run/{n}" for n in range(len(CASES))}:
            self.send_error(404)
            return
        if not run_lock.acquire(blocking=False):
            self.send_error(409, "A test is already running.")
            return
        try:
            imports, body = CASES[int(index)].split("with webdriver.Chrome() as driver:\n", 1)
            body = "".join("    " + line if line.strip() else line
                           for line in body.splitlines(keepends=True))
            code = (
                imports
                + "import time\nfrom selenium.common.exceptions import WebDriverException\n\n"
                + "with webdriver.Chrome() as driver:\n"
                + "    try:\n" + body
                + "    finally:\n"
                + "        try:\n"
                + "            while driver.window_handles:\n"
                + "                time.sleep(0.5)\n"
                + "        except WebDriverException:\n"
                + "            pass  # Closing Chrome ends the WebDriver session.\n"
            )
            process = subprocess.run(
                [sys.executable, "-c", code],
                capture_output=True, encoding="utf-8", errors="replace"
            )
            result = {"ok": process.returncode == 0,
                      "output": process.stdout + process.stderr}
        finally:
            run_lock.release()
        self.respond(200, json.dumps(result).encode("utf-8"), "application/json")


if __name__ == "__main__":
    if not HTML.is_file():
        sys.exit(f"Put {HTML.name} beside this runner. Keep the original filename.")
    with ThreadingHTTPServer(("127.0.0.1", 8765), ActivityHandler) as server:
        print(f"Open {URL} in your browser. Press Ctrl+C here to stop.", flush=True)
        webbrowser.open(URL)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
