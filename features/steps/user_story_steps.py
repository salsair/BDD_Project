from behave import then
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@then('the user story should be displayed correctly')
def step_check_user_story_display(context):
    context.wait.until(EC.presence_of_element_located((By.TAG_NAME, 'body')))
    assert "User Story" in context.driver.page_source
