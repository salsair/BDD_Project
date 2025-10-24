from behave import given, when, then
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import urllib.parse, os


# 🔹 Helper untuk buka file lokal sebagai URL
def local_file_url(rel_path):
    rel_path = rel_path.replace("file://", "").lstrip("/\\")
    abs_path = os.path.abspath(rel_path)
    return 'file:///' + urllib.parse.quote(abs_path.replace("\\", "/"))


# 🔹 Step umum (bisa dipakai di semua fitur)
@given('I open "{url}"')
def step_open(context, url):
    options = webdriver.ChromeOptions()
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    # options.add_argument("--headless")
    service = Service(ChromeDriverManager().install())
    context.driver = webdriver.Chrome(service=service, options=options)
    context.wait = WebDriverWait(context.driver, 10)
    context.driver.get(local_file_url(url))


@when('I fill "{element_id}" with "{text}"')
def step_fill(context, element_id, text):
    el = context.wait.until(EC.presence_of_element_located((By.ID, element_id)))
    el.clear()
    el.send_keys(text)


@when('I click "{button_id}"')
def step_click(context, button_id):
    btn = context.wait.until(EC.element_to_be_clickable((By.ID, button_id)))
    btn.click()


@then('I should see "{text}"')
def step_see(context, text):
    context.wait.until(EC.text_to_be_present_in_element((By.TAG_NAME, 'body'), text))
    assert text in context.driver.page_source
