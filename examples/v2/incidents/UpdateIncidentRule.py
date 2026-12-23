"""
Update an incident rule returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.incidents_api import IncidentsApi
from datadog_api_client.v2.model.incident_rule_condition import IncidentRuleCondition
from datadog_api_client.v2.model.incident_rule_patch_data_attributes_request import (
    IncidentRulePatchDataAttributesRequest,
)
from datadog_api_client.v2.model.incident_rule_patch_data_request import IncidentRulePatchDataRequest
from datadog_api_client.v2.model.incident_rule_patch_request import IncidentRulePatchRequest
from datadog_api_client.v2.model.incident_rule_query_condition import IncidentRuleQueryCondition
from datadog_api_client.v2.model.incident_rule_trigger_type import IncidentRuleTriggerType
from datadog_api_client.v2.model.incident_rule_type import IncidentRuleType
from uuid import UUID

body = IncidentRulePatchRequest(
    data=IncidentRulePatchDataRequest(
        id=UUID("00000000-0000-0000-0000-000000000000"),
        type=IncidentRuleType.INCIDENT_RULES,
        attributes=IncidentRulePatchDataAttributesRequest(
            condition=IncidentRuleQueryCondition(
                raw_query="severity:SEV-1",
                normalized_query="severity:SEV-1",
            ),
            conditions=[
                IncidentRuleCondition(
                    field="severity",
                    values=[
                        "SEV-1",
                        "SEV-2",
                    ],
                ),
            ],
            task_payload="{}",
            enabled=True,
            trigger=IncidentRuleTriggerType.INCIDENT_CREATED_TRIGGER,
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_incident_rule"] = True
with ApiClient(configuration) as api_client:
    api_instance = IncidentsApi(api_client)
    response = api_instance.update_incident_rule(rule_id=UUID("9b1deb4d-3b7d-4bad-9bdd-2b0d7b3dcb6d"), body=body)

    print(response)
