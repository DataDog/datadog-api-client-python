"""
Publish or unpublish an IaC custom rule returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.code_security_api import CodeSecurityApi
from datadog_api_client.v2.model.security_ia_c_custom_rule_publish_attributes import (
    SecurityIaCCustomRulePublishAttributes,
)
from datadog_api_client.v2.model.security_ia_c_custom_rule_publish_data import SecurityIaCCustomRulePublishData
from datadog_api_client.v2.model.security_ia_c_custom_rule_publish_request import SecurityIaCCustomRulePublishRequest
from datadog_api_client.v2.model.security_ia_c_custom_rule_type import SecurityIaCCustomRuleType

body = SecurityIaCCustomRulePublishRequest(
    data=SecurityIaCCustomRulePublishData(
        attributes=SecurityIaCCustomRulePublishAttributes(
            is_published=True,
        ),
        id="custom-terraform-aws-s3-bucket-without-encryption",
        type=SecurityIaCCustomRuleType.IAC_CUSTOM_RULES,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["publish_security_ia_c_custom_rule"] = True
with ApiClient(configuration) as api_client:
    api_instance = CodeSecurityApi(api_client)
    response = api_instance.publish_security_ia_c_custom_rule(rule_id="rule_id", body=body)

    print(response)
