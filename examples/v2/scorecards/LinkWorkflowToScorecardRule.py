"""
Link a workflow to a rule returns "No Content" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.scorecards_api import ScorecardsApi
from uuid import UUID

# there is a valid "create_scorecard_rule" in the system
CREATE_SCORECARD_RULE_DATA_ID = environ["CREATE_SCORECARD_RULE_DATA_ID"]

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["link_workflow_to_scorecard_rule"] = True
with ApiClient(configuration) as api_client:
    api_instance = ScorecardsApi(api_client)
    api_instance.link_workflow_to_scorecard_rule(
        rule_id=CREATE_SCORECARD_RULE_DATA_ID,
        workflow_id=UUID("9a3f1b2c-4d5e-4f60-8a7b-1c2d3e4f5a6b"),
    )
