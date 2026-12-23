"""
Create an incident rule returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.incidents_api import IncidentsApi
from datadog_api_client.v2.model.incident_rule_condition import IncidentRuleCondition
from datadog_api_client.v2.model.incident_rule_data_attributes_request import IncidentRuleDataAttributesRequest
from datadog_api_client.v2.model.incident_rule_data_request import IncidentRuleDataRequest
from datadog_api_client.v2.model.incident_rule_execution_type import IncidentRuleExecutionType
from datadog_api_client.v2.model.incident_rule_query_condition import IncidentRuleQueryCondition
from datadog_api_client.v2.model.incident_rule_request import IncidentRuleRequest
from datadog_api_client.v2.model.incident_rule_task_id_type import IncidentRuleTaskIDType
from datadog_api_client.v2.model.incident_rule_trigger_type import IncidentRuleTriggerType
from datadog_api_client.v2.model.incident_rule_type import IncidentRuleType
from uuid import UUID

body = IncidentRuleRequest(
    data=IncidentRuleDataRequest(
        type=IncidentRuleType.INCIDENT_RULES,
        attributes=IncidentRuleDataAttributesRequest(
            execution_type=IncidentRuleExecutionType.SINGLE_EXECUTION,
            condition_table_type=1,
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
            match_any_condition=False,
            task_id=IncidentRuleTaskIDType.NOTIFY_INCIDENT_HANDLES_JOB,
            task_payload="{}",
            enabled=True,
            incident_type_uuid=UUID("00000000-0000-0000-0000-000000000000"),
            trigger=IncidentRuleTriggerType.INCIDENT_CREATED_TRIGGER,
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_incident_rule"] = True
with ApiClient(configuration) as api_client:
    api_instance = IncidentsApi(api_client)
    response = api_instance.create_incident_rule(body=body)

    print(response)
