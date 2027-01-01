"""
Patch an entity returns "ACCEPTED" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.software_catalog_api import SoftwareCatalogApi
from datadog_api_client.v2.model.update_catalog_entity_request import UpdateCatalogEntityRequest
from datadog_api_client.v2.model.update_catalog_entity_request_metadata import UpdateCatalogEntityRequestMetadata

# there is a valid "entity" in the system
ENTITY_DATA_0_ATTRIBUTES_NAME = environ["ENTITY_DATA_0_ATTRIBUTES_NAME"]

body = UpdateCatalogEntityRequest(
    api_version="v3",
    kind="service",
    metadata=UpdateCatalogEntityRequestMetadata(
        name=ENTITY_DATA_0_ATTRIBUTES_NAME,
        description="Patched description",
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = SoftwareCatalogApi(api_client)
    response = api_instance.update_catalog_entity(body=body)

    print(response)
