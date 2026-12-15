"""
Remove a team owner from an issue returns "No Content" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.error_tracking_api import ErrorTrackingApi

# there is a valid "issue" in the system
ISSUE_ID = environ["ISSUE_ID"]

# there is a valid "dd_team" in the system
DD_TEAM_DATA_ID = environ["DD_TEAM_DATA_ID"]

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["add_error_tracking_issue_team_owner"] = True
configuration.unstable_operations["remove_error_tracking_issue_team_owner"] = True
with ApiClient(configuration) as api_client:
    api_instance = ErrorTrackingApi(api_client)
    api_instance.remove_error_tracking_issue_team_owner(
        issue_id=ISSUE_ID,
        team_id=DD_TEAM_DATA_ID,
    )
