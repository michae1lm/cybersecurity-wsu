# Class Activity — Web Testing with Python and Selenium

**Due:** 2026-11-30 23:59

<div>

# Class Activity — Web Testing with Python and Selenium

In this activity, you will verify your Selenium setup, run practice demos, and write one automated test for a workflow in your team’s web application.

## 1. Set up and verify Selenium

### Step 1. Save both files in the same folder

Download the two files provided with this activity and save them in **the same folder**:

- [selenium_activity_runner-1.py](../attachments/selenium-activity-runner-1.py) · [Download](https://github.com/michae1lm/cybersecurity-wsu/raw/refs/heads/main/courses/CPTS-322/materials/attachments/selenium-activity-runner-1.py)

- CptS_322_Selenium_Python_Activity.html

Keep the filenames exactly as shown. If your browser adds `(1)` to a filename, remove it. In File Explorer, open the folder containing both files, type `powershell` in the address bar, and press **Enter**. Run:

    Get-ChildItem CptS_322_Selenium_Python_Activity.html, selenium_activity_runner.py

**Check:** Both filenames should appear in the output. If either file is missing, put both files in the same folder and run the command again.

### Step 2. Install Selenium and check ChromeDriver

Make sure Google Chrome is installed. Run these commands in PowerShell:

    python -m pip install --upgrade selenium
    python -c "import selenium; print(selenium.__version__)"

**Check:** The second command should print a Selenium version number. If your computer uses `py` instead of `python`, use `py` in every Python command. If your Python is installed at `C:\Python312\python.exe`, you can use that path in place of `python`.

Next, check that Selenium can launch Chrome:

    python -c "from selenium import webdriver; driver = webdriver.Chrome(); print('Chrome started:', driver.capabilities['browserVersion']); input('Press Enter to close Chrome...'); driver.quit()"

**Check:** A Chrome window should open, and PowerShell should print `Chrome started:` followed by the browser version. Press **Enter in PowerShell** to close this check window. Selenium Manager normally handles ChromeDriver automatically. Keep your internet connection available for the first run. Selenium Manager documentation

### Step 3. Start the runner and confirm the setup is complete

In the same PowerShell window, run:

    python selenium_activity_runner.py

Leave PowerShell open. Use the tutorial tab that opens, or visit `http://127.0.0.1:8765/`.

1.  In the tutorial, go to **First test** and click **Run Python Selenium**.
2.  Inspect the separate Chrome demo window. It stays open until you close it.
3.  Close the demo window and return to the tutorial tab.

**Your setup is complete when the first demo opens Chrome and the tutorial displays `PASS` after you close the demo window.**

## 2. Complete the activity

1.  After the first test, run **one login demo** and **one form-control demo**. Before each run, predict what should happen. Compare your prediction with the result.
2.  Open **Show matching Python code**. Identify the **locator**, the **action**, and the **assertion** in each example.
3.  Choose a workflow in your team’s web application, such as signing in, submitting a form, or searching for an item. Write and run **one Selenium test** that verifies a specific requirement.

## 3. Submit your test evidence and reflection

Submit **one short write-up** containing:

- One test case and its Python code. Use your project test if possible.
- Terminal output or a screenshot showing the result. Label your evidence **Selenium** or **browser preview**.
- Your answers to the four reflection questions below.

If your project app or local Selenium setup is unavailable, include your **practice result**, your **proposed project test case and Python code**, and a brief explanation of what blocked you. Mark the project test **Blocked** and report the practice result separately.

### Reflection questions

1.  **What requirement did you test?** State the input, expected result, actual result, and verdict.
2.  **Which locator did you choose?** Show it and explain how you checked that it found the intended element.
3.  **Which assertion verifies the workflow?** Show it and describe an incorrect outcome that would make it fail.
4.  **What negative or boundary case would you add next?** Give a specific input and the expected result.

**Selenium references** · First WebDriver script · Waiting strategies · Select lists

</div>
