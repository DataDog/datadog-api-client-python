"""
Create an API data scanner returns "Created" response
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
from datadog_api_client.v2.model.application_security_data_scanner_create_attributes import (
    ApplicationSecurityDataScannerCreateAttributes,
)
from datadog_api_client.v2.model.application_security_data_scanner_create_data import (
    ApplicationSecurityDataScannerCreateData,
)
from datadog_api_client.v2.model.application_security_data_scanner_create_request import (
    ApplicationSecurityDataScannerCreateRequest,
)
from datadog_api_client.v2.model.application_security_data_scanner_tags import ApplicationSecurityDataScannerTags
from datadog_api_client.v2.model.application_security_data_scanner_type import ApplicationSecurityDataScannerType

body = ApplicationSecurityDataScannerCreateRequest(
    data=ApplicationSecurityDataScannerCreateData(
        type=ApplicationSecurityDataScannerType.APPLICATION_SECURITY_DATA_SCANNER,
        attributes=ApplicationSecurityDataScannerCreateAttributes(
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
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_application_security_data_scanner"] = True
with ApiClient(configuration) as api_client:
    api_instance = ApplicationSecurityApi(api_client)
    response = api_instance.create_application_security_data_scanner(body=body)

    print(response)
