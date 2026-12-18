"""
Search Workload Protection agent events returns "OK" response with pagination
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.csm_threats_api import CSMThreatsApi
from datadog_api_client.v2.model.csm_threats_agent_events_query_filter import CSMThreatsAgentEventsQueryFilter
from datadog_api_client.v2.model.csm_threats_agent_events_query_options import CSMThreatsAgentEventsQueryOptions
from datadog_api_client.v2.model.csm_threats_agent_events_query_page_options import (
    CSMThreatsAgentEventsQueryPageOptions,
)
from datadog_api_client.v2.model.csm_threats_agent_events_search_request import CSMThreatsAgentEventsSearchRequest
from datadog_api_client.v2.model.csm_threats_agent_events_sort import CSMThreatsAgentEventsSort

body = CSMThreatsAgentEventsSearchRequest(
    filter=CSMThreatsAgentEventsQueryFilter(
        _from="now-15m",
        include_internal_events=False,
        query="@evt.name:exec",
        to="now",
    ),
    options=CSMThreatsAgentEventsQueryOptions(
        time_offset=3600,
    ),
    page=CSMThreatsAgentEventsQueryPageOptions(
        cursor="eyJzdGFydEF0IjoiQVFBQUFYS2tMS3pPbm40NGV3QUFBQUJCV0V0clRFdDZVbG8zY3pCRmNsbHJiVmxDWlEifQ==",
        limit=25,
    ),
    sort=CSMThreatsAgentEventsSort.TIMESTAMP_ASCENDING,
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = CSMThreatsApi(api_client)
    items = api_instance.search_csm_threats_agent_events_with_pagination(body=body)
    for item in items:
        print(item)
