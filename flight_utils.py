"""Small helpers for dates, alerts and the browser."""
import random
import time
from datetime import datetime, timedelta
import calendar
import tkinter as tk
from tkinter import messagebox
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# ---------- Date helpers ----------
def date_in_words(selected_date: str) -> str:
    d = datetime.strptime(selected_date, "%Y-%m-%d")
    return d.strftime("%d %B %Y")


def weekday_name(date_text: str) -> str:
    d = datetime.strptime(date_text, "%Y-%m-%d")
    return d.strftime("%A")


def month_name(month_number: int) -> str:
    try:
        return calendar.month_name[month_number]
    except IndexError:
        return "Invalid month"


def is_first_date_greater(date1: str, date2: str) -> bool:
    try:
        d1 = datetime.strptime(date1, "%Y-%m-%d")
        d2 = datetime.strptime(date2, "%Y-%m-%d")
        return d1 > d2
    except ValueError:
        return False


def add_days(date_text: str, days: int):
    d = datetime.strptime(date_text, "%Y-%m-%d")
    future = d + timedelta(days=days)
    return future.strftime("%Y-%m-%d"), future.strftime("%A")


def find_year(month: int, day: int, weekday3: str):
    current_year = datetime.now().year
    weekdays_map = {'Mon': 0, 'Tue': 1, 'Wed': 2, 'Thu': 3, 'Fri': 4, 'Sat': 5, 'Sun': 6}
    if weekday3 not in weekdays_map:
        raise ValueError("weekday must look like 'Mon', 'Tue', ...")
    target = weekdays_map[weekday3]

    for year in range(current_year - 1, current_year + 2):
        try:
            d = datetime(year, month, day)
            if d.weekday() == target:
                return year
        except ValueError:
            continue
    return None


# ---------- UI alert ----------
def show_alert(message: str):
    root = tk.Tk()
    root.withdraw()
    messagebox.showerror("Error", message)
    root.destroy()


# ---------- Anti-bot movement (light) ----------
def move_random(driver, moves: int = 4):
    chain = ActionChains(driver)
    for _ in range(moves):
        x = random.randint(10, 120)
        y = random.randint(10, 80)
        chain.move_by_offset(x, y)
        time.sleep(random.uniform(0.3, 1.0))
    try:
        chain.perform()
    except Exception:
        pass


# ---------- SAFE “book” hook ----------
def open_booking_provider_best_effort(driver, timeout: int = 20):
    """
    ONLY clicks the “Book on …” link, if there is one, and then stops.
    It does NOT fill in personal details and does NOT go on to the payment.
    """
    wait = WebDriverWait(driver, timeout)
    # try several texts: Kayak changes provider
    xpaths = [
        "//a[contains(., 'Prenota')]",
        "//a[contains(., 'Book')]",
        "//button[contains(., 'Prenota')]",
        "//button[contains(., 'Book')]",
    ]
    for xp in xpaths:
        try:
            el = wait.until(EC.element_to_be_clickable((By.XPATH, xp)))
            el.click()
            return True
        except Exception:
            continue
    return False
