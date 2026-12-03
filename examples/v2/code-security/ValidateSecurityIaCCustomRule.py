"""
Validate an IaC custom rule returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.code_security_api import CodeSecurityApi
from datadog_api_client.v2.model.security_ia_c_custom_rule_platform import SecurityIaCCustomRulePlatform
from datadog_api_client.v2.model.security_ia_c_custom_rule_validation_request import (
    SecurityIaCCustomRuleValidationRequest,
)
from datadog_api_client.v2.model.security_ia_c_custom_rule_validation_request_attributes import (
    SecurityIaCCustomRuleValidationRequestAttributes,
)
from datadog_api_client.v2.model.security_ia_c_custom_rule_validation_request_data import (
    SecurityIaCCustomRuleValidationRequestData,
)
from datadog_api_client.v2.model.security_ia_c_custom_rule_validation_request_type import (
    SecurityIaCCustomRuleValidationRequestType,
)

body = SecurityIaCCustomRuleValidationRequest(
    data=SecurityIaCCustomRuleValidationRequestData(
        attributes=SecurityIaCCustomRuleValidationRequestAttributes(
            platform=SecurityIaCCustomRulePlatform.TERRAFORM,
            rego_query='package datadog\n\nDatadogPolicy contains result if {\n\tsome i, doc in input.document\n\tsome type, resources in doc.resource\n\tsome name, resource in resources\n\ttype == "aws_s3_bucket"\n\tnot resource.server_side_encryption_configuration\n\tresult := {\n\t\t"documentId": doc.id,\n\t\t"resourceType": type,\n\t\t"resourceName": name,\n\t\t"searchKey": sprintf("resource.%s.%s", [type, name]),\n\t}\n}',
            sample_file='resource "aws_s3_bucket" "my_bucket" {\n  bucket = "my-bucket"\n}',
        ),
        type=SecurityIaCCustomRuleValidationRequestType.IAC_CUSTOM_RULE_VALIDATION_REQUEST,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["validate_security_ia_c_custom_rule"] = True
with ApiClient(configuration) as api_client:
    api_instance = CodeSecurityApi(api_client)
    response = api_instance.validate_security_ia_c_custom_rule(body=body)

    print(response)
