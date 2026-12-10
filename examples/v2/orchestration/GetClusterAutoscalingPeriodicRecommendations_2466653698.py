"""
Get periodic cluster autoscaling recommendations decodes a populated response filtered by cluster ID
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.orchestration_api import OrchestrationApi

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["get_cluster_autoscaling_periodic_recommendations"] = True
with ApiClient(configuration) as api_client:
    api_instance = OrchestrationApi(api_client)
    response = api_instance.get_cluster_autoscaling_periodic_recommendations(
        cluster_name="sdk-test-cluster",
        filter_cluster_id="6f1e3b63-10cc-4ca6-9d64-cf73f65ed54f",
    )

    print(response)
