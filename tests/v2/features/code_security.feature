@endpoint(code-security) @endpoint(code-security-v2)
Feature: Code Security
  Manage the configuration of Code Security, such as custom IaC
  (Infrastructure as Code) rules written in Rego. See [Code
  Security](https://docs.datadoghq.com/security/code_security/) for more
  information.

  Background:
    Given a valid "apiKeyAuth" key in the system
    And a valid "appKeyAuth" key in the system
    And an instance of "CodeSecurity" API

  @generated @skip @team:ddoghq/k9-iac
  Scenario: Create an IaC custom rule returns "Bad Request" response
    Given operation "CreateSecurityIaCCustomRule" enabled
    And new "CreateSecurityIaCCustomRule" request
    And body with value {"data": {"attributes": {"category": "encryption", "cwe_id": "CWE-311", "description": "S3 buckets must encrypt data at rest.", "name": "S3 bucket without encryption", "platform": "terraform", "provider": "aws", "rego_query": "package datadog\n\nDatadogPolicy contains result if {\n\tsome i, doc in input.document\n\tsome type, resources in doc.resource\n\tsome name, resource in resources\n\ttype == \"aws_s3_bucket\"\n\tnot resource.server_side_encryption_configuration\n\tresult := {\n\t\t\"documentId\": doc.id,\n\t\t\"resourceType\": type,\n\t\t\"resourceName\": name,\n\t\t\"searchKey\": sprintf(\"resource.%s.%s\", [type, name]),\n\t}\n}", "sample_file": "resource \"aws_s3_bucket\" \"my_bucket\" {\n  bucket = \"my-bucket\"\n}", "severity": "high"}, "id": "custom-terraform-aws-s3-bucket-without-encryption", "type": "iac_custom_rules"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/k9-iac
  Scenario: Create an IaC custom rule returns "Conflict" response
    Given operation "CreateSecurityIaCCustomRule" enabled
    And new "CreateSecurityIaCCustomRule" request
    And body with value {"data": {"attributes": {"category": "encryption", "cwe_id": "CWE-311", "description": "S3 buckets must encrypt data at rest.", "name": "S3 bucket without encryption", "platform": "terraform", "provider": "aws", "rego_query": "package datadog\n\nDatadogPolicy contains result if {\n\tsome i, doc in input.document\n\tsome type, resources in doc.resource\n\tsome name, resource in resources\n\ttype == \"aws_s3_bucket\"\n\tnot resource.server_side_encryption_configuration\n\tresult := {\n\t\t\"documentId\": doc.id,\n\t\t\"resourceType\": type,\n\t\t\"resourceName\": name,\n\t\t\"searchKey\": sprintf(\"resource.%s.%s\", [type, name]),\n\t}\n}", "sample_file": "resource \"aws_s3_bucket\" \"my_bucket\" {\n  bucket = \"my-bucket\"\n}", "severity": "high"}, "id": "custom-terraform-aws-s3-bucket-without-encryption", "type": "iac_custom_rules"}}
    When the request is sent
    Then the response status is 409 Conflict

  @generated @skip @team:ddoghq/k9-iac
  Scenario: Create an IaC custom rule returns "Created" response
    Given operation "CreateSecurityIaCCustomRule" enabled
    And new "CreateSecurityIaCCustomRule" request
    And body with value {"data": {"attributes": {"category": "encryption", "cwe_id": "CWE-311", "description": "S3 buckets must encrypt data at rest.", "name": "S3 bucket without encryption", "platform": "terraform", "provider": "aws", "rego_query": "package datadog\n\nDatadogPolicy contains result if {\n\tsome i, doc in input.document\n\tsome type, resources in doc.resource\n\tsome name, resource in resources\n\ttype == \"aws_s3_bucket\"\n\tnot resource.server_side_encryption_configuration\n\tresult := {\n\t\t\"documentId\": doc.id,\n\t\t\"resourceType\": type,\n\t\t\"resourceName\": name,\n\t\t\"searchKey\": sprintf(\"resource.%s.%s\", [type, name]),\n\t}\n}", "sample_file": "resource \"aws_s3_bucket\" \"my_bucket\" {\n  bucket = \"my-bucket\"\n}", "severity": "high"}, "id": "custom-terraform-aws-s3-bucket-without-encryption", "type": "iac_custom_rules"}}
    When the request is sent
    Then the response status is 201 Created

  @generated @skip @team:ddoghq/k9-iac
  Scenario: Create an IaC custom rule returns "Not Found" response
    Given operation "CreateSecurityIaCCustomRule" enabled
    And new "CreateSecurityIaCCustomRule" request
    And body with value {"data": {"attributes": {"category": "encryption", "cwe_id": "CWE-311", "description": "S3 buckets must encrypt data at rest.", "name": "S3 bucket without encryption", "platform": "terraform", "provider": "aws", "rego_query": "package datadog\n\nDatadogPolicy contains result if {\n\tsome i, doc in input.document\n\tsome type, resources in doc.resource\n\tsome name, resource in resources\n\ttype == \"aws_s3_bucket\"\n\tnot resource.server_side_encryption_configuration\n\tresult := {\n\t\t\"documentId\": doc.id,\n\t\t\"resourceType\": type,\n\t\t\"resourceName\": name,\n\t\t\"searchKey\": sprintf(\"resource.%s.%s\", [type, name]),\n\t}\n}", "sample_file": "resource \"aws_s3_bucket\" \"my_bucket\" {\n  bucket = \"my-bucket\"\n}", "severity": "high"}, "id": "custom-terraform-aws-s3-bucket-without-encryption", "type": "iac_custom_rules"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/k9-iac
  Scenario: Delete an IaC custom rule returns "No Content" response
    Given operation "DeleteSecurityIaCCustomRule" enabled
    And new "DeleteSecurityIaCCustomRule" request
    And request contains "rule_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 204 No Content

  @generated @skip @team:ddoghq/k9-iac
  Scenario: Delete an IaC custom rule returns "Not Found" response
    Given operation "DeleteSecurityIaCCustomRule" enabled
    And new "DeleteSecurityIaCCustomRule" request
    And request contains "rule_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/k9-iac
  Scenario: Get an IaC custom rule returns "Not Found" response
    Given operation "GetSecurityIaCCustomRule" enabled
    And new "GetSecurityIaCCustomRule" request
    And request contains "rule_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/k9-iac
  Scenario: Get an IaC custom rule returns "OK" response
    Given operation "GetSecurityIaCCustomRule" enabled
    And new "GetSecurityIaCCustomRule" request
    And request contains "rule_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/k9-iac
  Scenario: List IaC custom rules returns "Bad Request" response
    Given operation "ListSecurityIaCCustomRules" enabled
    And new "ListSecurityIaCCustomRules" request
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/k9-iac
  Scenario: List IaC custom rules returns "Not Found" response
    Given operation "ListSecurityIaCCustomRules" enabled
    And new "ListSecurityIaCCustomRules" request
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/k9-iac
  Scenario: List IaC custom rules returns "OK" response
    Given operation "ListSecurityIaCCustomRules" enabled
    And new "ListSecurityIaCCustomRules" request
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/k9-iac
  Scenario: List the revisions of an IaC custom rule returns "Bad Request" response
    Given operation "ListSecurityIaCCustomRuleRevisions" enabled
    And new "ListSecurityIaCCustomRuleRevisions" request
    And request contains "rule_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/k9-iac
  Scenario: List the revisions of an IaC custom rule returns "Not Found" response
    Given operation "ListSecurityIaCCustomRuleRevisions" enabled
    And new "ListSecurityIaCCustomRuleRevisions" request
    And request contains "rule_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/k9-iac
  Scenario: List the revisions of an IaC custom rule returns "OK" response
    Given operation "ListSecurityIaCCustomRuleRevisions" enabled
    And new "ListSecurityIaCCustomRuleRevisions" request
    And request contains "rule_id" parameter from "REPLACE.ME"
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/k9-iac
  Scenario: Publish or unpublish an IaC custom rule returns "Bad Request" response
    Given operation "PublishSecurityIaCCustomRule" enabled
    And new "PublishSecurityIaCCustomRule" request
    And request contains "rule_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"is_published": true}, "id": "custom-terraform-aws-s3-bucket-without-encryption", "type": "iac_custom_rules"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/k9-iac
  Scenario: Publish or unpublish an IaC custom rule returns "Conflict" response
    Given operation "PublishSecurityIaCCustomRule" enabled
    And new "PublishSecurityIaCCustomRule" request
    And request contains "rule_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"is_published": true}, "id": "custom-terraform-aws-s3-bucket-without-encryption", "type": "iac_custom_rules"}}
    When the request is sent
    Then the response status is 409 Conflict

  @generated @skip @team:ddoghq/k9-iac
  Scenario: Publish or unpublish an IaC custom rule returns "Not Found" response
    Given operation "PublishSecurityIaCCustomRule" enabled
    And new "PublishSecurityIaCCustomRule" request
    And request contains "rule_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"is_published": true}, "id": "custom-terraform-aws-s3-bucket-without-encryption", "type": "iac_custom_rules"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/k9-iac
  Scenario: Publish or unpublish an IaC custom rule returns "OK" response
    Given operation "PublishSecurityIaCCustomRule" enabled
    And new "PublishSecurityIaCCustomRule" request
    And request contains "rule_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"is_published": true}, "id": "custom-terraform-aws-s3-bucket-without-encryption", "type": "iac_custom_rules"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/k9-iac
  Scenario: Update an IaC custom rule returns "Bad Request" response
    Given operation "UpdateSecurityIaCCustomRule" enabled
    And new "UpdateSecurityIaCCustomRule" request
    And request contains "rule_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"category": "encryption", "cwe_id": "CWE-311", "description": "S3 buckets must encrypt data at rest.", "is_published": true, "name": "S3 bucket without encryption", "platform": "terraform", "provider": "aws", "rego_query": "package datadog\n\nDatadogPolicy contains result if {\n\tsome i, doc in input.document\n\tsome type, resources in doc.resource\n\tsome name, resource in resources\n\ttype == \"aws_s3_bucket\"\n\tnot resource.server_side_encryption_configuration\n\tresult := {\n\t\t\"documentId\": doc.id,\n\t\t\"resourceType\": type,\n\t\t\"resourceName\": name,\n\t\t\"searchKey\": sprintf(\"resource.%s.%s\", [type, name]),\n\t}\n}", "sample_file": "resource \"aws_s3_bucket\" \"my_bucket\" {\n  bucket = \"my-bucket\"\n}", "severity": "high"}, "id": "custom-terraform-aws-s3-bucket-without-encryption", "type": "iac_custom_rules"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/k9-iac
  Scenario: Update an IaC custom rule returns "Conflict" response
    Given operation "UpdateSecurityIaCCustomRule" enabled
    And new "UpdateSecurityIaCCustomRule" request
    And request contains "rule_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"category": "encryption", "cwe_id": "CWE-311", "description": "S3 buckets must encrypt data at rest.", "is_published": true, "name": "S3 bucket without encryption", "platform": "terraform", "provider": "aws", "rego_query": "package datadog\n\nDatadogPolicy contains result if {\n\tsome i, doc in input.document\n\tsome type, resources in doc.resource\n\tsome name, resource in resources\n\ttype == \"aws_s3_bucket\"\n\tnot resource.server_side_encryption_configuration\n\tresult := {\n\t\t\"documentId\": doc.id,\n\t\t\"resourceType\": type,\n\t\t\"resourceName\": name,\n\t\t\"searchKey\": sprintf(\"resource.%s.%s\", [type, name]),\n\t}\n}", "sample_file": "resource \"aws_s3_bucket\" \"my_bucket\" {\n  bucket = \"my-bucket\"\n}", "severity": "high"}, "id": "custom-terraform-aws-s3-bucket-without-encryption", "type": "iac_custom_rules"}}
    When the request is sent
    Then the response status is 409 Conflict

  @generated @skip @team:ddoghq/k9-iac
  Scenario: Update an IaC custom rule returns "Not Found" response
    Given operation "UpdateSecurityIaCCustomRule" enabled
    And new "UpdateSecurityIaCCustomRule" request
    And request contains "rule_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"category": "encryption", "cwe_id": "CWE-311", "description": "S3 buckets must encrypt data at rest.", "is_published": true, "name": "S3 bucket without encryption", "platform": "terraform", "provider": "aws", "rego_query": "package datadog\n\nDatadogPolicy contains result if {\n\tsome i, doc in input.document\n\tsome type, resources in doc.resource\n\tsome name, resource in resources\n\ttype == \"aws_s3_bucket\"\n\tnot resource.server_side_encryption_configuration\n\tresult := {\n\t\t\"documentId\": doc.id,\n\t\t\"resourceType\": type,\n\t\t\"resourceName\": name,\n\t\t\"searchKey\": sprintf(\"resource.%s.%s\", [type, name]),\n\t}\n}", "sample_file": "resource \"aws_s3_bucket\" \"my_bucket\" {\n  bucket = \"my-bucket\"\n}", "severity": "high"}, "id": "custom-terraform-aws-s3-bucket-without-encryption", "type": "iac_custom_rules"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/k9-iac
  Scenario: Update an IaC custom rule returns "OK" response
    Given operation "UpdateSecurityIaCCustomRule" enabled
    And new "UpdateSecurityIaCCustomRule" request
    And request contains "rule_id" parameter from "REPLACE.ME"
    And body with value {"data": {"attributes": {"category": "encryption", "cwe_id": "CWE-311", "description": "S3 buckets must encrypt data at rest.", "is_published": true, "name": "S3 bucket without encryption", "platform": "terraform", "provider": "aws", "rego_query": "package datadog\n\nDatadogPolicy contains result if {\n\tsome i, doc in input.document\n\tsome type, resources in doc.resource\n\tsome name, resource in resources\n\ttype == \"aws_s3_bucket\"\n\tnot resource.server_side_encryption_configuration\n\tresult := {\n\t\t\"documentId\": doc.id,\n\t\t\"resourceType\": type,\n\t\t\"resourceName\": name,\n\t\t\"searchKey\": sprintf(\"resource.%s.%s\", [type, name]),\n\t}\n}", "sample_file": "resource \"aws_s3_bucket\" \"my_bucket\" {\n  bucket = \"my-bucket\"\n}", "severity": "high"}, "id": "custom-terraform-aws-s3-bucket-without-encryption", "type": "iac_custom_rules"}}
    When the request is sent
    Then the response status is 200 OK

  @generated @skip @team:ddoghq/k9-iac
  Scenario: Validate an IaC custom rule returns "Bad Request" response
    Given operation "ValidateSecurityIaCCustomRule" enabled
    And new "ValidateSecurityIaCCustomRule" request
    And body with value {"data": {"attributes": {"platform": "terraform", "rego_query": "package datadog\n\nDatadogPolicy contains result if {\n\tsome i, doc in input.document\n\tsome type, resources in doc.resource\n\tsome name, resource in resources\n\ttype == \"aws_s3_bucket\"\n\tnot resource.server_side_encryption_configuration\n\tresult := {\n\t\t\"documentId\": doc.id,\n\t\t\"resourceType\": type,\n\t\t\"resourceName\": name,\n\t\t\"searchKey\": sprintf(\"resource.%s.%s\", [type, name]),\n\t}\n}", "sample_file": "resource \"aws_s3_bucket\" \"my_bucket\" {\n  bucket = \"my-bucket\"\n}"}, "type": "iac_custom_rule_validation_request"}}
    When the request is sent
    Then the response status is 400 Bad Request

  @generated @skip @team:ddoghq/k9-iac
  Scenario: Validate an IaC custom rule returns "Not Found" response
    Given operation "ValidateSecurityIaCCustomRule" enabled
    And new "ValidateSecurityIaCCustomRule" request
    And body with value {"data": {"attributes": {"platform": "terraform", "rego_query": "package datadog\n\nDatadogPolicy contains result if {\n\tsome i, doc in input.document\n\tsome type, resources in doc.resource\n\tsome name, resource in resources\n\ttype == \"aws_s3_bucket\"\n\tnot resource.server_side_encryption_configuration\n\tresult := {\n\t\t\"documentId\": doc.id,\n\t\t\"resourceType\": type,\n\t\t\"resourceName\": name,\n\t\t\"searchKey\": sprintf(\"resource.%s.%s\", [type, name]),\n\t}\n}", "sample_file": "resource \"aws_s3_bucket\" \"my_bucket\" {\n  bucket = \"my-bucket\"\n}"}, "type": "iac_custom_rule_validation_request"}}
    When the request is sent
    Then the response status is 404 Not Found

  @generated @skip @team:ddoghq/k9-iac
  Scenario: Validate an IaC custom rule returns "OK" response
    Given operation "ValidateSecurityIaCCustomRule" enabled
    And new "ValidateSecurityIaCCustomRule" request
    And body with value {"data": {"attributes": {"platform": "terraform", "rego_query": "package datadog\n\nDatadogPolicy contains result if {\n\tsome i, doc in input.document\n\tsome type, resources in doc.resource\n\tsome name, resource in resources\n\ttype == \"aws_s3_bucket\"\n\tnot resource.server_side_encryption_configuration\n\tresult := {\n\t\t\"documentId\": doc.id,\n\t\t\"resourceType\": type,\n\t\t\"resourceName\": name,\n\t\t\"searchKey\": sprintf(\"resource.%s.%s\", [type, name]),\n\t}\n}", "sample_file": "resource \"aws_s3_bucket\" \"my_bucket\" {\n  bucket = \"my-bucket\"\n}"}, "type": "iac_custom_rule_validation_request"}}
    When the request is sent
    Then the response status is 200 OK
