Feature: Input User Story Page
  As a system analyst
  I want to add a new user story
  So that I can define system requirements easily

  Scenario: Add new user story
    Given I open "mocks/user_story.html"
    When I fill "user_story_title" with "As an Admin, I can manage users"
    And I fill "user_story_desc" with "Admins can create, edit, and remove user accounts."
    And I click "saveBtn"
    Then I should see "User story added successfully!"
    And the user story should be displayed correctly
