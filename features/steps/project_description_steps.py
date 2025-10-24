from behave import then
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@then('project data should be stored and redirected to user story page')
def step_check_redirect(context):
    # Tunggu elemen halaman hasil submit muncul
    context.wait.until(EC.presence_of_element_located((By.TAG_NAME, 'body')))
    current_url = context.driver.current_url
    assert "user_story.html" in current_url or "user_story" in context.driver.page_source
