"""
Update an existing scorecard rule returns "Rule updated successfully" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.scorecards_api import ScorecardsApi
from datadog_api_client.v2.model.rule_attributes_request import RuleAttributesRequest
from datadog_api_client.v2.model.rule_policy_type import RulePolicyType
from datadog_api_client.v2.model.rule_type import RuleType
from datadog_api_client.v2.model.scorecard_policy_scope import ScorecardPolicyScope
from datadog_api_client.v2.model.scorecard_policy_scope_entry import ScorecardPolicyScopeEntry
from datadog_api_client.v2.model.update_rule_request import UpdateRuleRequest
from datadog_api_client.v2.model.update_rule_request_data import UpdateRuleRequestData

body = UpdateRuleRequest(
    data=UpdateRuleRequestData(
        type=RuleType.RULE,
        attributes=RuleAttributesRequest(
            name="Team Defined",
            enabled=True,
            scorecard_id="q8MQxk8TCqrHnWkp",
            scorecard_name="Deployments automated via Deployment Trains",
            level=2,
            policy_scope=ScorecardPolicyScope(
                scopes=[
                    ScorecardPolicyScopeEntry(
                        kind="service",
                        query="team:my-team",
                    ),
                ],
            ),
            policy_type=RulePolicyType.DDSQL,
            policy_definition="SELECT 'service' AS entity_kind, service.name AS entity_key, CASE WHEN service.name IN (SELECT service_name FROM dd.service_deployments) THEN 'pass' ELSE 'fail' END AS state FROM dd.services AS service WHERE service.is_archived = FALSE",
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = ScorecardsApi(api_client)
    response = api_instance.update_scorecard_rule(rule_id="rule_id", body=body)

    print(response)
