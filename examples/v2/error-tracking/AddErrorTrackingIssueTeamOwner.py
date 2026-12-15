"""
Add a team owner to an issue returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.error_tracking_api import ErrorTrackingApi
from datadog_api_client.v2.model.issue_add_team_owner_request import IssueAddTeamOwnerRequest
from datadog_api_client.v2.model.issue_add_team_owner_request_data import IssueAddTeamOwnerRequestData
from datadog_api_client.v2.model.issue_team_type import IssueTeamType

# there is a valid "issue" in the system
ISSUE_ID = environ["ISSUE_ID"]

# there is a valid "dd_team" in the system
DD_TEAM_DATA_ID = environ["DD_TEAM_DATA_ID"]

body = IssueAddTeamOwnerRequest(
    data=IssueAddTeamOwnerRequestData(
        id=DD_TEAM_DATA_ID,
        type=IssueTeamType.TEAM,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["add_error_tracking_issue_team_owner"] = True
with ApiClient(configuration) as api_client:
    api_instance = ErrorTrackingApi(api_client)
    response = api_instance.add_error_tracking_issue_team_owner(issue_id=ISSUE_ID, body=body)

    print(response)
