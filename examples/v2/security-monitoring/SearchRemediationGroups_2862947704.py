"""
Search remediation groups filtered by status and assignee returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.security_monitoring_api import SecurityMonitoringApi
from datadog_api_client.v2.model.remediation_group_status import RemediationGroupStatus

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["search_remediation_groups"] = True
with ApiClient(configuration) as api_client:
    api_instance = SecurityMonitoringApi(api_client)
    response = api_instance.search_remediation_groups(
        filter_status=[
            RemediationGroupStatus.TRIAGE,
            RemediationGroupStatus.OPEN,
        ],
        filter_assignee_id=[
            "unassigned",
        ],
    )

    print(response)
