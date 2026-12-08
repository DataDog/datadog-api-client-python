"""
Remove insights from a case returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.case_management_api import CaseManagementApi
from datadog_api_client.v2.model.case_insight import CaseInsight
from datadog_api_client.v2.model.case_insight_type import CaseInsightType
from datadog_api_client.v2.model.case_insights_attributes import CaseInsightsAttributes
from datadog_api_client.v2.model.case_insights_data import CaseInsightsData
from datadog_api_client.v2.model.case_insights_request import CaseInsightsRequest
from datadog_api_client.v2.model.case_resource_type import CaseResourceType

body = CaseInsightsRequest(
    data=CaseInsightsData(
        attributes=CaseInsightsAttributes(
            insights=[
                CaseInsight(
                    ref="/security/signals?event=AQAAAYvzExampleSignalId",
                    resource_id="AQAAAYvzExampleSignalId",
                    type=CaseInsightType.SECURITY_SIGNAL,
                ),
            ],
        ),
        type=CaseResourceType.CASE,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = CaseManagementApi(api_client)
    response = api_instance.remove_case_insights(case_id="case_id", body=body)

    print(response)
