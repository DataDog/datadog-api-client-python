@endpoint(orchestration) @endpoint(orchestration-v2)
Feature: Orchestration
  Read periodic instance type recommendations for Kubernetes clusters.

  Background:
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "Orchestration" API
    And operation "GetClusterAutoscalingPeriodicRecommendations" enabled
    And new "GetClusterAutoscalingPeriodicRecommendations" request

  @replay-only @team:ddoghq/container-autoscaling
  Scenario: Get periodic cluster autoscaling recommendations decodes a populated response filtered by cluster ID
    Given request contains "cluster_name" parameter with value "sdk-test-cluster"
    And request contains "filter[cluster_id]" parameter with value "6f1e3b63-10cc-4ca6-9d64-cf73f65ed54f"
    When the request is sent
    Then the response status is 200 The latest recommendations, or an empty data array for a cluster that is not visible.
    And the response "data" has length 1
    And the response "data[0].type" is equal to "recommendation"
    And the response "data[0].attributes.cluster_id" is equal to "6f1e3b63-10cc-4ca6-9d64-cf73f65ed54f"
    And the response "data[0].attributes.cluster_name" is equal to "sdk-test-cluster"
    And the response "data[0].attributes.allocations" has length 1
    And the response "data[0].attributes.allocations[0].instance_type" is equal to "m7g.large"
    And the response "data[0].attributes.allocations[0].node_count" is equal to 2
    And the response "data[0].attributes.allocations[0].cost_per_hour" is equal to 1.25
    And the response "data[0].attributes.allocations[0].performance_adjusted_cost_per_hour" is equal to 1.0
    And the response "data[0].attributes.allocations[0].alternate_instance_types[0].instance_type" is equal to "m6g.large"
    And the response "meta.recommendation_version" is equal to "2f296685-9e88-475a-b1b3-e4c52eb33c54"
    And the response "meta" has field "generated_at"
    And the response "meta.stale" is false
    And the response "meta.totals.current_cost_per_hour" is equal to 2.0
    And the response "meta.totals.recommended_cost_per_hour" is equal to 1.25
    And the response "meta.totals.savings_per_hour" is equal to 0.75

  @generated @skip @team:ddoghq/container-autoscaling
  Scenario: Get periodic cluster autoscaling recommendations returns "More than one visible cluster has the requested name." response
    Given request contains "cluster_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 409 More than one visible cluster has the requested name.

  @generated @skip @team:ddoghq/container-autoscaling
  Scenario: Get periodic cluster autoscaling recommendations returns "The cluster is unsupported or does not have a recommendation yet." response
    Given request contains "cluster_name" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 The cluster is unsupported or does not have a recommendation yet.

  @team:ddoghq/container-autoscaling
  Scenario: Get periodic cluster autoscaling recommendations returns "The latest recommendations, or an empty data array for a cluster that is not visible." response
    Given request contains "cluster_name" parameter with value "cascl-sdk-missing-{{ unique_lower_alnum }}"
    When the request is sent
    Then the response status is 200 The latest recommendations, or an empty data array for a cluster that is not visible.
    And the response "data" has length 0
