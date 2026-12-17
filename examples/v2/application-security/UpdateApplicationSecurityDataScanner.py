"""
Update an API data scanner returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.application_security_api import ApplicationSecurityApi
from datadog_api_client.v2.model.application_security_data_scanner_condition import (
    ApplicationSecurityDataScannerCondition,
)
from datadog_api_client.v2.model.application_security_data_scanner_condition_operator import (
    ApplicationSecurityDataScannerConditionOperator,
)
from datadog_api_client.v2.model.application_security_data_scanner_condition_options import (
    ApplicationSecurityDataScannerConditionOptions,
)
from datadog_api_client.v2.model.application_security_data_scanner_condition_parameters import (
    ApplicationSecurityDataScannerConditionParameters,
)
from datadog_api_client.v2.model.application_security_data_scanner_tags import ApplicationSecurityDataScannerTags
from datadog_api_client.v2.model.application_security_data_scanner_type import ApplicationSecurityDataScannerType
from datadog_api_client.v2.model.application_security_data_scanner_update_attributes import (
    ApplicationSecurityDataScannerUpdateAttributes,
)
from datadog_api_client.v2.model.application_security_data_scanner_update_data import (
    ApplicationSecurityDataScannerUpdateData,
)
from datadog_api_client.v2.model.application_security_data_scanner_update_request import (
    ApplicationSecurityDataScannerUpdateRequest,
)

body = ApplicationSecurityDataScannerUpdateRequest(
    data=ApplicationSecurityDataScannerUpdateData(
        id="2f2d5b2e-3f6a-4c8e-9a51-0b7d4c1e8f20",
        type=ApplicationSecurityDataScannerType.APPLICATION_SECURITY_DATA_SCANNER,
        attributes=ApplicationSecurityDataScannerUpdateAttributes(
            name="My token scanner",
            description="Finds API tokens in request and response parameters.",
            key=ApplicationSecurityDataScannerCondition(
                operator=ApplicationSecurityDataScannerConditionOperator.MATCH_REGEX,
                parameters=ApplicationSecurityDataScannerConditionParameters(
                    regex="(?i)token",
                    list=[
                        "api_token",
                    ],
                    options=ApplicationSecurityDataScannerConditionOptions(
                        case_sensitive=False,
                        min_length=8,
                    ),
                ),
            ),
            value=ApplicationSecurityDataScannerCondition(
                operator=ApplicationSecurityDataScannerConditionOperator.MATCH_REGEX,
                parameters=ApplicationSecurityDataScannerConditionParameters(
                    regex="(?i)token",
                    list=[
                        "api_token",
                    ],
                    options=ApplicationSecurityDataScannerConditionOptions(
                        case_sensitive=False,
                        min_length=8,
                    ),
                ),
            ),
            tags=ApplicationSecurityDataScannerTags(
                category="credentials",
                type="token",
            ),
            is_enabled=False,
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_application_security_data_scanner"] = True
with ApiClient(configuration) as api_client:
    api_instance = ApplicationSecurityApi(api_client)
    response = api_instance.update_application_security_data_scanner(scanner_id="scanner_id", body=body)

    print(response)
