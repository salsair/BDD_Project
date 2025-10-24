from behave import when, then
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

@when('I edit and save stories')
def step_edit_and_save(context):
    context.driver.find_element(By.ID, "btnEdit").click()
    time.sleep(1)
    context.driver.find_element(By.ID, "btnEdit").click()
    time.sleep(0.8)

@when('I accept the stories')
def step_accept_stories(context):
    context.driver.find_element(By.ID, "btnAccept").click()
    time.sleep(1)

@then('I should see success message')
def step_see_success(context):
    body_text = context.driver.page_source
    assert "User stories accepted and saved as final." in body_text
