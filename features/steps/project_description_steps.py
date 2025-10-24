from behave import when, then
import time

@when('I submit the project form')
def step_submit_form(context):
    context.driver.find_element("id", "btnSubmit").click()
    time.sleep(1)

@then('I should be redirected to user story page')
def step_redirect(context):
    time.sleep(1.5)
    assert "user_story.html" in context.driver.current_url
