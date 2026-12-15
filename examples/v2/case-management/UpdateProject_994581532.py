"""
Update a project with pinned Jira integration template returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.case_management_api import CaseManagementApi
from datadog_api_client.v2.model.integration_jira import IntegrationJira
from datadog_api_client.v2.model.integration_jira_inbound_creation import IntegrationJiraInboundCreation
from datadog_api_client.v2.model.project_resource_type import ProjectResourceType
from datadog_api_client.v2.model.project_settings import ProjectSettings
from datadog_api_client.v2.model.project_update import ProjectUpdate
from datadog_api_client.v2.model.project_update_attributes import ProjectUpdateAttributes
from datadog_api_client.v2.model.project_update_request import ProjectUpdateRequest

body = ProjectUpdateRequest(
    data=ProjectUpdate(
        type=ProjectResourceType.PROJECT,
        attributes=ProjectUpdateAttributes(
            settings=ProjectSettings(
                integration_jira=IntegrationJira(
                    template_id="8c6a4d6e-3f2b-4c1a-9e7d-2b5f0a1c9d84",
                    inbound_creation=IntegrationJiraInboundCreation(
                        enabled=True,
                        work_type_id="00000000-0000-0000-0000-000000000001",
                    ),
                ),
            ),
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = CaseManagementApi(api_client)
    response = api_instance.update_project(project_id="project_id", body=body)

    print(response)
