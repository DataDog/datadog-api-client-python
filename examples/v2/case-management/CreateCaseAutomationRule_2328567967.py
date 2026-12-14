"""
Create an automation rule with integration template routing returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.case_management_api import CaseManagementApi
from datadog_api_client.v2.model.automation_rule_action import AutomationRuleAction
from datadog_api_client.v2.model.automation_rule_action_data import AutomationRuleActionData
from datadog_api_client.v2.model.automation_rule_action_type import AutomationRuleActionType
from datadog_api_client.v2.model.automation_rule_create import AutomationRuleCreate
from datadog_api_client.v2.model.automation_rule_create_attributes import AutomationRuleCreateAttributes
from datadog_api_client.v2.model.automation_rule_create_request import AutomationRuleCreateRequest
from datadog_api_client.v2.model.automation_rule_trigger import AutomationRuleTrigger
from datadog_api_client.v2.model.automation_rule_trigger_data import AutomationRuleTriggerData
from datadog_api_client.v2.model.automation_rule_trigger_type import AutomationRuleTriggerType
from datadog_api_client.v2.model.case_automation_rule_resource_type import CaseAutomationRuleResourceType
from datadog_api_client.v2.model.case_automation_rule_state import CaseAutomationRuleState
from uuid import UUID

body = AutomationRuleCreateRequest(
    data=AutomationRuleCreate(
        attributes=AutomationRuleCreateAttributes(
            action=AutomationRuleAction(
                data=AutomationRuleActionData(
                    template_id=UUID("8c6a4d6e-3f2b-4c1a-9e7d-2b5f0a1c9d84"),
                ),
                type=AutomationRuleActionType.ROUTE_TO_INTEGRATION,
            ),
            name="Route critical work items to Jira",
            query="priority:P1",
            state=CaseAutomationRuleState.ENABLED,
            trigger=AutomationRuleTrigger(
                data=AutomationRuleTriggerData(),
                type=AutomationRuleTriggerType.CASE_UPDATED,
            ),
        ),
        type=CaseAutomationRuleResourceType.RULE,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = CaseManagementApi(api_client)
    response = api_instance.create_case_automation_rule(project_id="project_id", body=body)

    print(response)
