# For Firefox Only!

from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from datetime import date, timedelta

options = webdriver.FirefoxOptions()

# True if using Windows, False if using Mac
use_windows = False

# Windows
if use_windows:
    options.binary_location = r"C:\Program Files\Mozilla Firefox\firefox.exe"
    options.profile = r"C:\Users\Admin\AppData\Roaming\Mozilla\Firefox\Profiles\MjKDbJUf.Profile 1"
    service = Service(executable_path="geckodriver.exe")

# Mac
else:
    options.binary_location = r"/Applications/Firefox.app/Contents/MacOS/firefox"
    options.profile = r"/Users/likeru/Library/Application Support/Firefox/Profiles/x8i783ts.default-release"
    service = Service(executable_path="./geckodriver")

driver = webdriver.Firefox(service=service, options=options)

# Loads NLB seat booking website
driver.get("https://www.nlb.gov.sg/seatbooking/")


# Selects the library that you want
library_selector = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable(
        (By.CSS_SELECTOR, "input[aria-label='Select library']")
    )
)
library_selector.click()

library = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable(
        (By.XPATH, "//label[normalize-space()='Choa Chu Kang Library']")
    )
)
driver.execute_script("arguments[0].click();", library)


# Selects the area of the library where you want to seat
area_selector = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable(
        (By.CSS_SELECTOR, "input[aria-label='Select area']")
    )
)
area_selector.click()

area = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable(
        (By.XPATH, "//label[normalize-space()='Adult Zone, Level 4']")
    )
)
driver.execute_script("arguments[0].click();", area)


# Selects the date
date_selector = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable(
        (By.CSS_SELECTOR, "input[aria-label='Select date']")
    )
)
date_selector.click()

tomorrow = date.today() + timedelta(days=1)
tomorrow_day = str(tomorrow.day)

date = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable(
        (By.XPATH, f"//button[.//div[text()='{tomorrow_day}']]")
    )
)
driver.execute_script("arguments[0].click();", date)

# Selects the time
time_selector = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable(
        (By.CSS_SELECTOR, "input[aria-label='Select time']")
    )
)
time_selector.click()

time = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable(
        (By.XPATH, "//label[normalize-space()='1:30 pm']")
    )
)
driver.execute_script("arguments[0].click();", time)


# Selects the duration
duration_selector = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable(
        (By.CSS_SELECTOR, "input[aria-label='Select duration']")
    )
)
duration_selector.click()

duration = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable(
        (By.XPATH, "//label[normalize-space()='1:00']")
    )
)
driver.execute_script("arguments[0].click();", duration)

# Check available slots
check_slots = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable(
        (By.XPATH, "//button[normalize-space()='Check available slots']")
    )
)
check_slots.click()

# Book the slot
book_slot = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable(
        (By.XPATH, "//button[normalize-space()='Book']")
    )
)
book_slot.click()

# Confirm booking
confirm = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable(
        (By.XPATH, "//button[normalize-space()='Confirm']")
    )
)
driver.execute_script("arguments[0].click();", confirm)

# TODO:
# Work on preferred seating and confirm click button. If preferred seating is unavailable, keep going down until it is. Go down from 1 to the end
# Sometimes will auto log out, can I set it so that it is able to auto log in for me?
# Refactor the code and put them into functions (lots of repetitiveness)
# Send back a message that the booking was successful (though might not need it, sends an email after all)
# Make it so that if I were to tell AI what I want, it would dynamically adjust the values (Harder but I think it's possible)
# Add buffer time to the program so that slower devices like the pi would be able to book exactly on the dot