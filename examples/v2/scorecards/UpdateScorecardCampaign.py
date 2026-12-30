"""
Update a campaign returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.scorecards_api import ScorecardsApi
from datadog_api_client.v2.model.campaign_priority import CampaignPriority
from datadog_api_client.v2.model.campaign_type import CampaignType
from datadog_api_client.v2.model.scorecard_policy_scope import ScorecardPolicyScope
from datadog_api_client.v2.model.scorecard_policy_scope_entry import ScorecardPolicyScopeEntry
from datadog_api_client.v2.model.update_campaign_request import UpdateCampaignRequest
from datadog_api_client.v2.model.update_campaign_request_attributes import UpdateCampaignRequestAttributes
from datadog_api_client.v2.model.update_campaign_request_data import UpdateCampaignRequestData
from datetime import datetime
from dateutil.tz import tzutc

body = UpdateCampaignRequest(
    data=UpdateCampaignRequestData(
        type=CampaignType.CAMPAIGN,
        attributes=UpdateCampaignRequestAttributes(
            name="Q1 Security Campaign",
            key="q1-security-2024",
            description="Campaign to improve security posture for Q1 2024.",
            guidance="Please ensure all services pass the security requirements.",
            owner_id="550e8400-e29b-41d4-a716-446655440000",
            entity_scope="kind:service AND team:platform",
            policy_scope=ScorecardPolicyScope(
                scopes=[
                    ScorecardPolicyScopeEntry(
                        kind="service",
                        query="team:my-team",
                    ),
                ],
            ),
            priority=CampaignPriority.HIGH,
            status="in_progress",
            start_date=datetime(2024, 1, 1, 0, 0, tzinfo=tzutc()),
            due_date=datetime(2024, 3, 31, 23, 59, 59, tzinfo=tzutc()),
            rule_ids=[
                "q8MQxk8TCqrHnWkx",
                "r9NRyl9UDrsIoXly",
            ],
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = ScorecardsApi(api_client)
    response = api_instance.update_scorecard_campaign(campaign_id="c10ODp0VCrrIpXmz", body=body)

    print(response)
