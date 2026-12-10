"""
Get periodic cluster autoscaling recommendations returns "The latest recommendations, or an empty data array for a
cluster that is not visible." response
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
        cluster_name="cascl-sdk-missing-exampleorchestration",
    )

    print(response)
