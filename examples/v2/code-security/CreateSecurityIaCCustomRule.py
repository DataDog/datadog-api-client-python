"""
Create an IaC custom rule returns "Created" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.code_security_api import CodeSecurityApi
from datadog_api_client.v2.model.security_ia_c_custom_rule_category import SecurityIaCCustomRuleCategory
from datadog_api_client.v2.model.security_ia_c_custom_rule_create_attributes import (
    SecurityIaCCustomRuleCreateAttributes,
)
from datadog_api_client.v2.model.security_ia_c_custom_rule_create_data import SecurityIaCCustomRuleCreateData
from datadog_api_client.v2.model.security_ia_c_custom_rule_create_request import SecurityIaCCustomRuleCreateRequest
from datadog_api_client.v2.model.security_ia_c_custom_rule_platform import SecurityIaCCustomRulePlatform
from datadog_api_client.v2.model.security_ia_c_custom_rule_severity import SecurityIaCCustomRuleSeverity
from datadog_api_client.v2.model.security_ia_c_custom_rule_type import SecurityIaCCustomRuleType

body = SecurityIaCCustomRuleCreateRequest(
    data=SecurityIaCCustomRuleCreateData(
        attributes=SecurityIaCCustomRuleCreateAttributes(
            category=SecurityIaCCustomRuleCategory.ENCRYPTION,
            cwe_id="CWE-311",
            description="S3 buckets must encrypt data at rest.",
            name="S3 bucket without encryption",
            platform=SecurityIaCCustomRulePlatform.TERRAFORM,
            provider="aws",
            rego_query='package datadog\n\nDatadogPolicy contains result if {\n\tsome i, doc in input.document\n\tsome type, resources in doc.resource\n\tsome name, resource in resources\n\ttype == "aws_s3_bucket"\n\tnot resource.server_side_encryption_configuration\n\tresult := {\n\t\t"documentId": doc.id,\n\t\t"resourceType": type,\n\t\t"resourceName": name,\n\t\t"searchKey": sprintf("resource.%s.%s", [type, name]),\n\t}\n}',
            sample_file='resource "aws_s3_bucket" "my_bucket" {\n  bucket = "my-bucket"\n}',
            severity=SecurityIaCCustomRuleSeverity.HIGH,
        ),
        id="custom-terraform-aws-s3-bucket-without-encryption",
        type=SecurityIaCCustomRuleType.IAC_CUSTOM_RULES,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["create_security_ia_c_custom_rule"] = True
with ApiClient(configuration) as api_client:
    api_instance = CodeSecurityApi(api_client)
    response = api_instance.create_security_ia_c_custom_rule(body=body)

    print(response)
