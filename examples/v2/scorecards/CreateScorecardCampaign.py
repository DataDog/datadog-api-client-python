"""
Create a new campaign returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.scorecards_api import ScorecardsApi
from datadog_api_client.v2.model.campaign_priority import CampaignPriority
from datadog_api_client.v2.model.campaign_type import CampaignType
from datadog_api_client.v2.model.create_campaign_request import CreateCampaignRequest
from datadog_api_client.v2.model.create_campaign_request_attributes import CreateCampaignRequestAttributes
from datadog_api_client.v2.model.create_campaign_request_data import CreateCampaignRequestData
from datadog_api_client.v2.model.scorecard_policy_scope import ScorecardPolicyScope
from datadog_api_client.v2.model.scorecard_policy_scope_entry import ScorecardPolicyScopeEntry
from datetime import datetime
from dateutil.tz import tzutc

# there is a valid "create_scorecard_rule" in the system
CREATE_SCORECARD_RULE_DATA_ID = environ["CREATE_SCORECARD_RULE_DATA_ID"]

body = CreateCampaignRequest(
    data=CreateCampaignRequestData(
        attributes=CreateCampaignRequestAttributes(
            name="Example-Scorecard",
            key="examplescorecard",
            owner_id="550e8400-e29b-41d4-a716-446655440000",
            start_date=datetime(2026, 1, 1, 0, 0, tzinfo=tzutc()),
            priority=CampaignPriority.HIGH,
            policy_scope=ScorecardPolicyScope(
                scopes=[
                    ScorecardPolicyScopeEntry(
                        kind="service",
                        query="*:*",
                    ),
                ],
            ),
            rule_ids=[
                CREATE_SCORECARD_RULE_DATA_ID,
            ],
        ),
        type=CampaignType.CAMPAIGN,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = ScorecardsApi(api_client)
    response = api_instance.create_scorecard_campaign(body=body)

    print(response)
