Feature: User Story Review Page
  As a system analyst
  I want to view and edit the generated user stories
  So that I can finalize them for project documentation

  Scenario: Review and accept generated user stories
    Given I open "mocks/user_story.html"
    Then I should see "Generated from project description — please review."
    When I click "btnEdit"
    And I click "btnEdit" 
    And I click "btnAccept"
    Then I should see "User stories accepted and saved as final."
