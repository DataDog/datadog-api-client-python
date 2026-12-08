"""
Create a case with insights returns "CREATED" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.case_management_api import CaseManagementApi
from datadog_api_client.v2.model.case_create import CaseCreate
from datadog_api_client.v2.model.case_create_attributes import CaseCreateAttributes
from datadog_api_client.v2.model.case_create_relationships import CaseCreateRelationships
from datadog_api_client.v2.model.case_create_request import CaseCreateRequest
from datadog_api_client.v2.model.case_insight import CaseInsight
from datadog_api_client.v2.model.case_insight_type import CaseInsightType
from datadog_api_client.v2.model.case_priority import CasePriority
from datadog_api_client.v2.model.case_resource_type import CaseResourceType
from datadog_api_client.v2.model.project_relationship import ProjectRelationship
from datadog_api_client.v2.model.project_relationship_data import ProjectRelationshipData
from datadog_api_client.v2.model.project_resource_type import ProjectResourceType

body = CaseCreateRequest(
    data=CaseCreate(
        attributes=CaseCreateAttributes(
            priority=CasePriority.NOT_DEFINED,
            title="Case with insights in 0cfbc5cbc676ee71",
            type_id="00000000-0000-0000-0000-000000000001",
            insights=[
                CaseInsight(
                    type=CaseInsightType.SECURITY_SIGNAL,
                    ref="/security/signals?event=AQAAAYvzExampleSignalId",
                    resource_id="AQAAAYvzExampleSignalId",
                ),
                CaseInsight(
                    type=CaseInsightType.ERROR_TRACKING,
                    ref="/error-tracking/issue/2841440d-e780-4fe2-96cd-6a8c1d194da5",
                    resource_id="2841440d-e780-4fe2-96cd-6a8c1d194da5",
                ),
            ],
        ),
        relationships=CaseCreateRelationships(
            project=ProjectRelationship(
                data=ProjectRelationshipData(
                    id="d4bbe1af-f36e-42f1-87c1-493ca35c320e",
                    type=ProjectResourceType.PROJECT,
                ),
            ),
        ),
        type=CaseResourceType.CASE,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = CaseManagementApi(api_client)
    response = api_instance.create_case(body=body)

    print(response)
