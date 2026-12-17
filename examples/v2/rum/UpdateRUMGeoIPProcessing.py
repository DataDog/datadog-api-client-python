"""
Update GeoIP processing configuration returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.rum_api import RUMApi
from datadog_api_client.v2.model.rum_geo_ip_processing_type import RUMGeoIPProcessingType
from datadog_api_client.v2.model.rum_geo_ip_processing_update_attributes import RUMGeoIPProcessingUpdateAttributes
from datadog_api_client.v2.model.rum_geo_ip_processing_update_data import RUMGeoIPProcessingUpdateData
from datadog_api_client.v2.model.rum_geo_ip_processing_update_request import RUMGeoIPProcessingUpdateRequest

# there is a valid "rum_application" in the system
RUM_APPLICATION_DATA_ID = environ["RUM_APPLICATION_DATA_ID"]

body = RUMGeoIPProcessingUpdateRequest(
    data=RUMGeoIPProcessingUpdateData(
        attributes=RUMGeoIPProcessingUpdateAttributes(
            remove_geo=False,
            remove_ip=True,
        ),
        id=RUM_APPLICATION_DATA_ID,
        type=RUMGeoIPProcessingType.RUM_GEOIP_PROCESSING,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = RUMApi(api_client)
    response = api_instance.update_rum_geo_ip_processing(app_id=RUM_APPLICATION_DATA_ID, body=body)

    print(response)
