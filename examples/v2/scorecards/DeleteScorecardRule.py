"""
Delete a rule returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.scorecards_api import ScorecardsApi

# there is a valid "rule_in_new_scorecard" in the system
RULE_IN_NEW_SCORECARD_DATA_ID = environ["RULE_IN_NEW_SCORECARD_DATA_ID"]

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = ScorecardsApi(api_client)
    api_instance.delete_scorecard_rule(
        rule_id=RULE_IN_NEW_SCORECARD_DATA_ID,
    )
