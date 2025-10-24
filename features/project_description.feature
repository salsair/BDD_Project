Feature: Input Project Description Page
  As a user
  I want to fill in the project description form
  So that I can save the details of my project

  Scenario: Fill and submit project description form
    Given I open "mocks/project_description.html"
    When I fill "main_goal" with "Help farmers optimize crops"
    And I fill "users" with "Farmers, agricultural analysts"
    And I fill "features" with "Soil monitoring, weather prediction"
    And I fill "flow" with "Collect data -> analyze -> suggest actions"
    And I fill "scope" with "Focus on smallholder farms"
    And I fill "extra" with "Includes IoT sensor integration"
    And I click "submitBtn"
    Then I should see "Project description submitted successfully!"
    And project data should be stored and redirected to user story page
