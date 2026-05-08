# For Firefox Only!

from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.keys import Keys
from datetime import date, datetime, timedelta
import time
from dotenv import load_dotenv
import os

load_dotenv()

USERNAME = os.getenv("LIBRARY_USERNAME")
PASSWORD = os.getenv("LIBRARY_PASSWORD")

options = webdriver.FirefoxOptions()

# URL for NLB seat booking website
URL = "https://www.nlb.gov.sg/seatbooking/"

# True if using Windows, False if using Mac
USE_WINDOWS = True

# Windows
if USE_WINDOWS:
    options.binary_location = r"C:\Program Files\Mozilla Firefox\firefox.exe"
    # Use a seperate profile for faster loading times
    options.profile = r"C:\Users\likeru\AppData\Roaming\Mozilla\Firefox\Profiles\0c0B3rqx.Profile 2"
    service = Service(executable_path=r"C:\Users\likeru\Desktop\library-booking-bot\geckodriver.exe")

# Mac
else:
    options.binary_location = r"/Applications/Firefox.app/Contents/MacOS/firefox"
    options.profile = r"/Users/likeru/Library/Application Support/Firefox/Profiles/x8i783ts.default-release"
    service = Service(executable_path="./geckodriver")

driver = webdriver.Firefox(service=service, options=options)

def main():
    
    driver.get(URL)
    # NOTE: 24 hour time format
    # wait_until(15, 37, 0)
    start_time = time.time()
    driver.refresh()
    select_library("Choa Chu Kang Library")
    select_area("Adult Zone, Level 4")
    # NOTE: "today" or "tomorrow"
    select_date("tomorrow")
    # NOTE: "10:00 am" to "8:00 pm", 15 minute increments
    select_time("1:00 pm")
    # NOTE: "0:30" to "4:00", 15 minute increments
    select_duration("1:00")
    click_check_available_slots()
    click_book_button()
    select_seat()
    # confirm_booking()
    end_time = time.time()
    print(f"Finished in {end_time - start_time:.2f} seconds")


# Selects the library to visit
def select_library(library):
    library_selector = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "input[aria-label='Select library']")
        )
    )
    library_selector.click()

    select_library = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (By.XPATH, f"//label[normalize-space()='{library}']")
        )
    )
    driver.execute_script("arguments[0].click();", select_library)


# Selects the area of the library to sit
def select_area(area):
    area_selector = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "input[aria-label='Select area']")
        )
    )
    area_selector.click()

    select_area = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (By.XPATH, f"//label[normalize-space()='{area}']")
        )
    )
    driver.execute_script("arguments[0].click();", select_area)


# Selects the date of visit (Either today or tommorrow)
def select_date(today_or_tomorrow):
    date_selector = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "input[aria-label='Select date']")
        )
    )
    date_selector.click()

    if today_or_tomorrow.lower() == "today":
        day_today = str(date.today().day)

        select_date = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(
                (By.XPATH, f"//button[.//div[text()='{day_today}']]")
            )
        )
        driver.execute_script("arguments[0].click();", select_date)

    elif today_or_tomorrow.lower() == "tomorrow":
        
        tomorrow = date.today() + timedelta(days=1)
        day_tomorrow = str(tomorrow.day)

        select_date = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(
                (By.XPATH, f"//button[.//div[text()='{day_tomorrow}']]")
            )
        )
        driver.execute_script("arguments[0].click();", select_date)

# Selects the time of visit
def select_time(time):
    time_selector = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "input[aria-label='Select time']")
        )
    )
    time_selector.click()

    select_time = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (By.XPATH, f"//label[normalize-space()='{time}']")
        )
    )
    driver.execute_script("arguments[0].click();", select_time)


# Selects the duration of the visit
def select_duration(duration):
    duration_selector = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "input[aria-label='Select duration']")
        )
    )
    duration_selector.click()

    select_duration = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (By.XPATH, f"//label[normalize-space()='{duration}']")
        )
    )
    driver.execute_script("arguments[0].click();", select_duration)

# Check available slots
def click_check_available_slots():
    check_available_slots = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[normalize-space()='Check available slots']")
        )
    )
    check_available_slots.click()

# Book the slot
def click_book_button():

    book_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[normalize-space()='Book' or normalize-space()='Login to Book']")
        )
    )
    button_text = book_button.text.strip()

    book_button.click()

    # If button is showing login to book, then run the auto login function
    if button_text == "LOGIN TO BOOK":
        auto_login()
        click_book_button()
    

# Selects a seat starting from S1 all the way down 
def select_seat():
    seat_selector = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (By.XPATH, "//div[contains(., 'Preferred Seat')]//input[@readonly]")
        )
    )
    driver.execute_script("arguments[0].click();", seat_selector)

    seats = [f"S{i}" for i in range(1, 17)]

    for seat in seats:
        try:
            select_seat = WebDriverWait(driver, 1).until(
                EC.element_to_be_clickable(
                    (By.XPATH, f"//label[normalize-space()='{seat}']")
                )
            )
            driver.execute_script("arguments[0].click();", select_seat)
            print(f"Selected {seat}")
            break

        except TimeoutException:
            print(f"{seat} not available")

# Confirm booking
def confirm_booking():
    confirm = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[normalize-space()='Confirm']")
        )
    )
    driver.execute_script("arguments[0].click();", confirm)

def auto_login():
    username = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (By.ID, "username")
        )
    )
    username.send_keys(USERNAME)

    password = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (By.ID, "password")
        )
    )
    password.send_keys(PASSWORD)

    password.send_keys(Keys.ENTER)

def wait_until(hour, minute, second=0):
    target_time = datetime.now().replace(
    hour=hour,
    minute=minute,
    second=second,
    microsecond=0
    )

    while datetime.now() < target_time:
        time.sleep(0.1)

main()

# TODO:
# Work on preferred seating and confirm click button. ✅
# Refactor the code and put them into functions (lots of repetitiveness) ✅
# If preferred seating is unavailable, keep going down until it is. Go down from 1 to the end ✅
# Sometimes will auto log out, can I set it so that it is able to auto log in for me? ✅
# Add buffer time to the program so that slower devices like the pi would be able to book exactly on the dot ✅
# Make it so that if I were to tell AI what I want, it would dynamically adjust the values (Optional)
# Rebuilt this code in Playwright (the more modern version of selenium)