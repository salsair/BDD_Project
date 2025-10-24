Feature: Input Project Description Page
  As a user
  I want to fill in the project description form
  So that I can generate user stories automatically

  Scenario: Fill and submit project description form
    Given I open "mocks/project_description.html"
    When I fill "mainGoal" with "Help people manage money efficiently"
    And I fill "users" with "Investor, Trader, Admin"
    And I fill "features" with "Track portfolios, Give AI recommendations, Real-time analytics"
    And I fill "flow" with "User logs in -> Adds data -> Gets insights"
    And I fill "scope" with "Focus on individuals not companies"
    And I fill "more" with "Integrates with stock APIs"
    And I click "btnSubmit"
    Then I should be redirected to user story page
