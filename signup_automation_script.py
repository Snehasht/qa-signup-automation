import email
import imaplib
import random
import re
import time
import uuid

from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

from config import GMAIL_ADDRESS, GMAIL_APP_PASSWORD


# ---------- Read the OTP from Gmail ----------
def read_text(message):
    """Return the email's subject and body as plain text."""
    text = str(message.get("Subject", "")) + " "
    for part in message.walk():
        if part.get_content_type() in ("text/plain", "text/html"):
            text += part.get_payload(decode=True).decode(errors="ignore") + " "
    text = re.sub(r"<style.*?</style>", " ", text, flags=re.S | re.I)
    return re.sub(r"<[^>]+>", " ", text)


def wait_for_otp(address, timeout=90):
    """Check Gmail every 3 seconds until the 6-digit code arrives."""
    end = time.time() + timeout
    with imaplib.IMAP4_SSL("imap.gmail.com") as mail:
        mail.login(GMAIL_ADDRESS, GMAIL_APP_PASSWORD)
        while time.time() < end:
            for folder in ("INBOX", '"[Gmail]/Spam"'):
                status, _ = mail.select(folder)
                if status != "OK":
                    continue
                _, found = mail.search(None, "TO", f'"{address}"')
                for number in reversed(found[0].split()):
                    _, data = mail.fetch(number, "(RFC822)")
                    message = email.message_from_bytes(data[0][1])
                    code = re.search(r"(?<![#\d])\d{6}(?!\d)", read_text(message))
                    if code:
                        return code.group()
            time.sleep(3)
    raise TimeoutError("No OTP email received")


# ---------- New test data for every run ----------
name, domain = GMAIL_ADDRESS.split("@")
test_email = f"{name}+{uuid.uuid4().hex[:6]}@{domain}"
phone = "98" + str(random.randint(10000000, 99999999))
print("Test email:", test_email)


# ---------- Signup ----------
driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 20)

driver.get("https://authorized-partner.vercel.app/")
print("Homepage opened")

signup = wait.until(
    EC.element_to_be_clickable((By.XPATH, "//a[@href='/register']"))
)
signup.click()

# Accept Terms and Conditions
terms = wait.until(EC.element_to_be_clickable((By.ID, "remember")))
terms.click()
print("Terms accepted")

continue_button = wait.until(
    EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Continue']"))
)
continue_button.click()

# Account Details
wait.until(
    EC.visibility_of_element_located((By.NAME, "firstName"))
).send_keys("Sneha")
driver.find_element(By.NAME, "lastName").send_keys("Test")
driver.find_element(By.NAME, "email").send_keys(test_email)
driver.find_element(By.NAME, "phoneNumber").send_keys(phone)
driver.find_element(By.NAME, "password").send_keys("@Password123")
driver.find_element(By.NAME, "confirmPassword").send_keys("@Password123")
print("Account details filled")

next_button = wait.until(
    EC.element_to_be_clickable(
        (By.XPATH, "//button[@type='submit' and normalize-space()='Next']")
    )
)
next_button.click()

# Email Verification (OTP)
otp_box = wait.until(
    EC.presence_of_element_located((
        By.CSS_SELECTOR,
        "input[data-input-otp], input[autocomplete='one-time-code'], input[maxlength='1'], input[maxlength='6']",
    ))
)
print("Waiting for the OTP email...")
code = wait_for_otp(test_email)
print("OTP received")

otp_box.click()
ActionChains(driver).send_keys(code).perform()

verify_button = wait.until(
    EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Verify')]"))
)
verify_button.click()
print("OTP submitted")

# Agency Details
wait.until(
    EC.visibility_of_element_located((By.NAME, "agency_name"))
).send_keys("Himalayan Demo Travels")
driver.find_element(By.NAME, "role_in_agency").send_keys("Travel Agent")
driver.find_element(By.NAME, "agency_email").send_keys(f"agent{uuid.uuid4().hex[:6]}@example.org")
driver.find_element(By.NAME, "agency_website").send_keys("example.org")
driver.find_element(By.NAME, "agency_address").send_keys("Kathmandu, Nepal")
print("Agency details filled")

# Region of Operation
region = wait.until(
    EC.element_to_be_clickable(
        (By.XPATH, "//button[@role='combobox' and .//span[contains(text(),'Select Your Region of Operation')]]")
    )
)
region.click()

nepal = wait.until(
    EC.element_to_be_clickable(
        (By.XPATH, "//div[contains(@class,'cursor-pointer')]/span[normalize-space()='Nepal']")
    )
)
nepal.click()
print("Nepal selected")

# Close the dropdown and go to page 3
ActionChains(driver).send_keys(Keys.ESCAPE).perform()

wait.until(
    EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Next']"))
).click()
print("Moved to page 3")

# Page 3: Professional Experience
wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//button[@role='combobox' and contains(., 'Experience Level')]")
)).click()
time.sleep(1)
ActionChains(driver).send_keys(Keys.ARROW_DOWN, Keys.ENTER).perform()
time.sleep(1)

driver.find_element(By.CSS_SELECTOR, "input[placeholder^='Enter an approximate']").send_keys("50")
driver.find_element(By.CSS_SELECTOR, "input[placeholder*='Undergraduate']").send_keys("Undergraduate admissions to Canada")
driver.find_element(By.CSS_SELECTOR, "input[placeholder*='90']").send_keys("90")

for service in ["Career Counseling", "Admission Applications"]:
    wait.until(EC.element_to_be_clickable(
        (By.XPATH, f"//label[normalize-space()='{service}']")
    )).click()

wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//button[normalize-space()='Next']")
)).click()
print("Moved to page 4")

# Page 4: Verification and Preferences
import base64, os

# create two small dummy documents to upload
png = base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==")
for filename in ["registration.png", "certificate.png"]:
    with open(filename, "wb") as f:
        f.write(png)

wait.until(EC.visibility_of_element_located(
    (By.CSS_SELECTOR, "input[placeholder^='Enter your registration']")
)).send_keys("REG-12345")

wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//button[@role='combobox' and contains(., 'Preferred Countries')]")
)).click()
wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//div[contains(@class,'cursor-pointer')]/span[normalize-space()='Australia']")
)).click()
ActionChains(driver).send_keys(Keys.ESCAPE).perform()

for institution in ["Universities", "Colleges"]:
    wait.until(EC.element_to_be_clickable(
        (By.XPATH, f"//label[normalize-space()='{institution}']")
    )).click()

driver.find_element(By.CSS_SELECTOR, "input[placeholder*='ICEF']").send_keys("ICEF Certified Education Agent")

uploads = driver.find_elements(By.CSS_SELECTOR, "input[type='file']")
uploads[0].send_keys(os.path.abspath("registration.png"))
uploads[1].send_keys(os.path.abspath("certificate.png"))
time.sleep(3)

wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//button[normalize-space()='Submit']")
)).click()
print("Form submitted")

# Confirm the signup worked: the profile page must appear
wait.until(EC.visibility_of_element_located(
    (By.XPATH, "//*[normalize-space()='My Profile']")
))
print("Final URL:", driver.current_url)
driver.save_screenshot("success.png")
print("Signup completed successfully!")
driver.quit()