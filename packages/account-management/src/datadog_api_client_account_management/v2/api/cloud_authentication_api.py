# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Any, Dict

from datadog_api_client_core.api_client import ApiClient, Endpoint as _Endpoint, package_user_agent
from datadog_api_client_core.configuration import Configuration
from datadog_api_client_core.model_utils import (
    UUID,
)
from datadog_api_client_account_management.v2.model.aws_cloud_auth_intake_mappings_response import (
    AWSCloudAuthIntakeMappingsResponse,
)
from datadog_api_client_account_management.v2.model.aws_cloud_auth_intake_mapping_response import (
    AWSCloudAuthIntakeMappingResponse,
)
from datadog_api_client_account_management.v2.model.aws_cloud_auth_intake_mapping_create_request import (
    AWSCloudAuthIntakeMappingCreateRequest,
)
from datadog_api_client_account_management.v2.model.aws_cloud_auth_intake_mapping_update_request import (
    AWSCloudAuthIntakeMappingUpdateRequest,
)
from datadog_api_client_account_management.v2.model.aws_cloud_auth_persona_mappings_response import (
    AWSCloudAuthPersonaMappingsResponse,
)
from datadog_api_client_account_management.v2.model.aws_cloud_auth_persona_mapping_response import (
    AWSCloudAuthPersonaMappingResponse,
)
from datadog_api_client_account_management.v2.model.aws_cloud_auth_persona_mapping_create_request import (
    AWSCloudAuthPersonaMappingCreateRequest,
)
from datadog_api_client_account_management.v2.model.git_hub_cloud_auth_intake_mappings_response import (
    GitHubCloudAuthIntakeMappingsResponse,
)
from datadog_api_client_account_management.v2.model.git_hub_cloud_auth_intake_mapping_response import (
    GitHubCloudAuthIntakeMappingResponse,
)
from datadog_api_client_account_management.v2.model.git_hub_cloud_auth_intake_mapping_create_request import (
    GitHubCloudAuthIntakeMappingCreateRequest,
)
from datadog_api_client_account_management.v2.model.git_hub_cloud_auth_persona_mappings_response import (
    GitHubCloudAuthPersonaMappingsResponse,
)
from datadog_api_client_account_management.v2.model.git_hub_cloud_auth_persona_mapping_response import (
    GitHubCloudAuthPersonaMappingResponse,
)
from datadog_api_client_account_management.v2.model.git_hub_cloud_auth_persona_mapping_create_request import (
    GitHubCloudAuthPersonaMappingCreateRequest,
)
from datadog_api_client_account_management.v2.model.oidc_cloud_auth_intake_mappings_response import (
    OIDCCloudAuthIntakeMappingsResponse,
)
from datadog_api_client_account_management.v2.model.oidc_cloud_auth_intake_mapping_response import (
    OIDCCloudAuthIntakeMappingResponse,
)
from datadog_api_client_account_management.v2.model.oidc_cloud_auth_intake_mapping_create_request import (
    OIDCCloudAuthIntakeMappingCreateRequest,
)
from datadog_api_client_account_management.v2.model.oidc_cloud_auth_persona_mappings_response import (
    OIDCCloudAuthPersonaMappingsResponse,
)
from datadog_api_client_account_management.v2.model.oidc_cloud_auth_persona_mapping_response import (
    OIDCCloudAuthPersonaMappingResponse,
)
from datadog_api_client_account_management.v2.model.oidc_cloud_auth_persona_mapping_create_request import (
    OIDCCloudAuthPersonaMappingCreateRequest,
)
from datadog_api_client_account_management.v2.model.oidc_cloud_auth_providers_response import (
    OIDCCloudAuthProvidersResponse,
)
from datadog_api_client_account_management.v2.model.oidc_cloud_auth_provider_response import (
    OIDCCloudAuthProviderResponse,
)
from datadog_api_client_account_management.v2.model.oidc_cloud_auth_provider_create_request import (
    OIDCCloudAuthProviderCreateRequest,
)
from datadog_api_client_account_management.v2.model.terraform_cloud_auth_persona_mappings_response import (
    TerraformCloudAuthPersonaMappingsResponse,
)
from datadog_api_client_account_management.v2.model.terraform_cloud_auth_persona_mapping_response import (
    TerraformCloudAuthPersonaMappingResponse,
)
from datadog_api_client_account_management.v2.model.terraform_cloud_auth_persona_mapping_create_request import (
    TerraformCloudAuthPersonaMappingCreateRequest,
)
from datadog_api_client_account_management.version import __version__

_USER_AGENT = package_user_agent("account-management", __version__)


class CloudAuthenticationApi:
    """
    Configure AWS, GitHub, HCP Terraform, and Custom OIDC cloud authentication for persona and intake authentication through the Datadog API.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._create_aws_cloud_auth_intake_mapping_endpoint = _Endpoint(
            settings={
                "response_type": (AWSCloudAuthIntakeMappingResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/wif/aws/intake_mapping",
                "operation_id": "create_aws_cloud_auth_intake_mapping",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (AWSCloudAuthIntakeMappingCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_aws_cloud_auth_persona_mapping_endpoint = _Endpoint(
            settings={
                "response_type": (AWSCloudAuthPersonaMappingResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/wif/aws/persona_mapping",
                "operation_id": "create_aws_cloud_auth_persona_mapping",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (AWSCloudAuthPersonaMappingCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_git_hub_cloud_auth_intake_mapping_endpoint = _Endpoint(
            settings={
                "response_type": (GitHubCloudAuthIntakeMappingResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/wif/github/intake_mapping",
                "operation_id": "create_git_hub_cloud_auth_intake_mapping",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (GitHubCloudAuthIntakeMappingCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_git_hub_cloud_auth_persona_mapping_endpoint = _Endpoint(
            settings={
                "response_type": (GitHubCloudAuthPersonaMappingResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/wif/github/persona_mapping",
                "operation_id": "create_git_hub_cloud_auth_persona_mapping",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (GitHubCloudAuthPersonaMappingCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_oidc_cloud_auth_intake_mapping_endpoint = _Endpoint(
            settings={
                "response_type": (OIDCCloudAuthIntakeMappingResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/wif/oidc/intake_mapping",
                "operation_id": "create_oidc_cloud_auth_intake_mapping",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (OIDCCloudAuthIntakeMappingCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_oidc_cloud_auth_persona_mapping_endpoint = _Endpoint(
            settings={
                "response_type": (OIDCCloudAuthPersonaMappingResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/wif/oidc/persona_mapping",
                "operation_id": "create_oidc_cloud_auth_persona_mapping",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (OIDCCloudAuthPersonaMappingCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_oidc_cloud_auth_provider_endpoint = _Endpoint(
            settings={
                "response_type": (OIDCCloudAuthProviderResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/wif/oidc/provider",
                "operation_id": "create_oidc_cloud_auth_provider",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (OIDCCloudAuthProviderCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_terraform_cloud_auth_persona_mapping_endpoint = _Endpoint(
            settings={
                "response_type": (TerraformCloudAuthPersonaMappingResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/wif/terraform/persona_mapping",
                "operation_id": "create_terraform_cloud_auth_persona_mapping",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (TerraformCloudAuthPersonaMappingCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._delete_aws_cloud_auth_intake_mapping_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/wif/aws/intake_mapping/{intake_mapping_id}",
                "operation_id": "delete_aws_cloud_auth_intake_mapping",
                "http_method": "DELETE",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "intake_mapping_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "intake_mapping_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_aws_cloud_auth_persona_mapping_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/wif/aws/persona_mapping/{persona_mapping_id}",
                "operation_id": "delete_aws_cloud_auth_persona_mapping",
                "http_method": "DELETE",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "persona_mapping_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "persona_mapping_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_git_hub_cloud_auth_intake_mapping_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/wif/github/intake_mapping/{intake_mapping_id}",
                "operation_id": "delete_git_hub_cloud_auth_intake_mapping",
                "http_method": "DELETE",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "intake_mapping_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "intake_mapping_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_git_hub_cloud_auth_persona_mapping_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/wif/github/persona_mapping/{persona_mapping_id}",
                "operation_id": "delete_git_hub_cloud_auth_persona_mapping",
                "http_method": "DELETE",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "persona_mapping_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "persona_mapping_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_oidc_cloud_auth_intake_mapping_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/wif/oidc/intake_mapping/{intake_mapping_id}",
                "operation_id": "delete_oidc_cloud_auth_intake_mapping",
                "http_method": "DELETE",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "intake_mapping_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "intake_mapping_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_oidc_cloud_auth_persona_mapping_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/wif/oidc/persona_mapping/{persona_mapping_id}",
                "operation_id": "delete_oidc_cloud_auth_persona_mapping",
                "http_method": "DELETE",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "persona_mapping_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "persona_mapping_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_oidc_cloud_auth_provider_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/wif/oidc/provider/{provider_id}",
                "operation_id": "delete_oidc_cloud_auth_provider",
                "http_method": "DELETE",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "provider_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "provider_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_terraform_cloud_auth_persona_mapping_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/wif/terraform/persona_mapping/{persona_mapping_id}",
                "operation_id": "delete_terraform_cloud_auth_persona_mapping",
                "http_method": "DELETE",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "persona_mapping_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "persona_mapping_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._get_aws_cloud_auth_intake_mapping_endpoint = _Endpoint(
            settings={
                "response_type": (AWSCloudAuthIntakeMappingResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/wif/aws/intake_mapping/{intake_mapping_id}",
                "operation_id": "get_aws_cloud_auth_intake_mapping",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "intake_mapping_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "intake_mapping_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_aws_cloud_auth_persona_mapping_endpoint = _Endpoint(
            settings={
                "response_type": (AWSCloudAuthPersonaMappingResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/wif/aws/persona_mapping/{persona_mapping_id}",
                "operation_id": "get_aws_cloud_auth_persona_mapping",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "persona_mapping_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "persona_mapping_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_git_hub_cloud_auth_intake_mapping_endpoint = _Endpoint(
            settings={
                "response_type": (GitHubCloudAuthIntakeMappingResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/wif/github/intake_mapping/{intake_mapping_id}",
                "operation_id": "get_git_hub_cloud_auth_intake_mapping",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "intake_mapping_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "intake_mapping_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_git_hub_cloud_auth_persona_mapping_endpoint = _Endpoint(
            settings={
                "response_type": (GitHubCloudAuthPersonaMappingResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/wif/github/persona_mapping/{persona_mapping_id}",
                "operation_id": "get_git_hub_cloud_auth_persona_mapping",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "persona_mapping_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "persona_mapping_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_oidc_cloud_auth_intake_mapping_endpoint = _Endpoint(
            settings={
                "response_type": (OIDCCloudAuthIntakeMappingResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/wif/oidc/intake_mapping/{intake_mapping_id}",
                "operation_id": "get_oidc_cloud_auth_intake_mapping",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "intake_mapping_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "intake_mapping_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_oidc_cloud_auth_persona_mapping_endpoint = _Endpoint(
            settings={
                "response_type": (OIDCCloudAuthPersonaMappingResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/wif/oidc/persona_mapping/{persona_mapping_id}",
                "operation_id": "get_oidc_cloud_auth_persona_mapping",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "persona_mapping_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "persona_mapping_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_oidc_cloud_auth_provider_endpoint = _Endpoint(
            settings={
                "response_type": (OIDCCloudAuthProviderResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/wif/oidc/provider/{provider_id}",
                "operation_id": "get_oidc_cloud_auth_provider",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "provider_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "provider_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_terraform_cloud_auth_persona_mapping_endpoint = _Endpoint(
            settings={
                "response_type": (TerraformCloudAuthPersonaMappingResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/wif/terraform/persona_mapping/{persona_mapping_id}",
                "operation_id": "get_terraform_cloud_auth_persona_mapping",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "persona_mapping_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "persona_mapping_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_aws_cloud_auth_intake_mappings_endpoint = _Endpoint(
            settings={
                "response_type": (AWSCloudAuthIntakeMappingsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/wif/aws/intake_mapping",
                "operation_id": "list_aws_cloud_auth_intake_mappings",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_aws_cloud_auth_persona_mappings_endpoint = _Endpoint(
            settings={
                "response_type": (AWSCloudAuthPersonaMappingsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/wif/aws/persona_mapping",
                "operation_id": "list_aws_cloud_auth_persona_mappings",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_git_hub_cloud_auth_intake_mappings_endpoint = _Endpoint(
            settings={
                "response_type": (GitHubCloudAuthIntakeMappingsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/wif/github/intake_mapping",
                "operation_id": "list_git_hub_cloud_auth_intake_mappings",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_git_hub_cloud_auth_persona_mappings_endpoint = _Endpoint(
            settings={
                "response_type": (GitHubCloudAuthPersonaMappingsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/wif/github/persona_mapping",
                "operation_id": "list_git_hub_cloud_auth_persona_mappings",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_oidc_cloud_auth_intake_mappings_endpoint = _Endpoint(
            settings={
                "response_type": (OIDCCloudAuthIntakeMappingsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/wif/oidc/intake_mapping",
                "operation_id": "list_oidc_cloud_auth_intake_mappings",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_oidc_cloud_auth_persona_mappings_endpoint = _Endpoint(
            settings={
                "response_type": (OIDCCloudAuthPersonaMappingsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/wif/oidc/persona_mapping",
                "operation_id": "list_oidc_cloud_auth_persona_mappings",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_oidc_cloud_auth_providers_endpoint = _Endpoint(
            settings={
                "response_type": (OIDCCloudAuthProvidersResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/wif/oidc/provider",
                "operation_id": "list_oidc_cloud_auth_providers",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_terraform_cloud_auth_persona_mappings_endpoint = _Endpoint(
            settings={
                "response_type": (TerraformCloudAuthPersonaMappingsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/wif/terraform/persona_mapping",
                "operation_id": "list_terraform_cloud_auth_persona_mappings",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._update_aws_cloud_auth_intake_mapping_endpoint = _Endpoint(
            settings={
                "response_type": (AWSCloudAuthIntakeMappingResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/wif/aws/intake_mapping/{intake_mapping_id}",
                "operation_id": "update_aws_cloud_auth_intake_mapping",
                "http_method": "PATCH",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "intake_mapping_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "intake_mapping_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (AWSCloudAuthIntakeMappingUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

    def create_aws_cloud_auth_intake_mapping(
        self,
        body: AWSCloudAuthIntakeMappingCreateRequest,
    ) -> AWSCloudAuthIntakeMappingResponse:
        """Create an AWS cloud authentication intake mapping.

        Create an AWS cloud authentication intake mapping to authorize an AWS ARN pattern for Agent authentication. The AWS account must already be integrated with Datadog. Patterns that conflict with existing intake or persona mappings are rejected.

        :type body: AWSCloudAuthIntakeMappingCreateRequest
        :rtype: AWSCloudAuthIntakeMappingResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_aws_cloud_auth_intake_mapping_endpoint.call_with_http_info(**kwargs)

    def create_aws_cloud_auth_persona_mapping(
        self,
        body: AWSCloudAuthPersonaMappingCreateRequest,
    ) -> AWSCloudAuthPersonaMappingResponse:
        """Create an AWS cloud authentication persona mapping.

        Create an AWS cloud authentication persona mapping. This endpoint associates an AWS IAM principal with a Datadog user.

        :type body: AWSCloudAuthPersonaMappingCreateRequest
        :rtype: AWSCloudAuthPersonaMappingResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_aws_cloud_auth_persona_mapping_endpoint.call_with_http_info(**kwargs)

    def create_git_hub_cloud_auth_intake_mapping(
        self,
        body: GitHubCloudAuthIntakeMappingCreateRequest,
    ) -> GitHubCloudAuthIntakeMappingResponse:
        """Create a GitHub cloud auth intake mapping.

        Create a GitHub cloud authentication intake mapping. This endpoint entitles a matching GitHub Actions OIDC principal to request Datadog API keys.

        :type body: GitHubCloudAuthIntakeMappingCreateRequest
        :rtype: GitHubCloudAuthIntakeMappingResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_git_hub_cloud_auth_intake_mapping_endpoint.call_with_http_info(**kwargs)

    def create_git_hub_cloud_auth_persona_mapping(
        self,
        body: GitHubCloudAuthPersonaMappingCreateRequest,
    ) -> GitHubCloudAuthPersonaMappingResponse:
        """Create a GitHub cloud auth persona mapping.

        Create a GitHub cloud authentication persona mapping. This endpoint associates a GitHub Actions OIDC principal with a Datadog user. The mapped principal can request an impersonation token.

        :type body: GitHubCloudAuthPersonaMappingCreateRequest
        :rtype: GitHubCloudAuthPersonaMappingResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_git_hub_cloud_auth_persona_mapping_endpoint.call_with_http_info(**kwargs)

    def create_oidc_cloud_auth_intake_mapping(
        self,
        body: OIDCCloudAuthIntakeMappingCreateRequest,
    ) -> OIDCCloudAuthIntakeMappingResponse:
        """Create a Custom OIDC intake mapping.

        Create a Custom OIDC intake mapping. An intake mapping lets tokens from a registered Custom OIDC
        provider submit telemetry when their claims match the mapping. Custom OIDC authentication
        must be enabled for the organization.

        :type body: OIDCCloudAuthIntakeMappingCreateRequest
        :rtype: OIDCCloudAuthIntakeMappingResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_oidc_cloud_auth_intake_mapping_endpoint.call_with_http_info(**kwargs)

    def create_oidc_cloud_auth_persona_mapping(
        self,
        body: OIDCCloudAuthPersonaMappingCreateRequest,
    ) -> OIDCCloudAuthPersonaMappingResponse:
        """Create a Custom OIDC persona mapping.

        Map token claims from a registered Custom OIDC provider to a Datadog user or service account. The caller must be authorized to map to the target account.

        :type body: OIDCCloudAuthPersonaMappingCreateRequest
        :rtype: OIDCCloudAuthPersonaMappingResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_oidc_cloud_auth_persona_mapping_endpoint.call_with_http_info(**kwargs)

    def create_oidc_cloud_auth_provider(
        self,
        body: OIDCCloudAuthProviderCreateRequest,
    ) -> OIDCCloudAuthProviderResponse:
        """Create a Custom OIDC provider.

        Register an OIDC issuer, signing-key discovery configuration, and accepted audiences. Provider names and issuer URLs must be unique within the organization.

        :type body: OIDCCloudAuthProviderCreateRequest
        :rtype: OIDCCloudAuthProviderResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_oidc_cloud_auth_provider_endpoint.call_with_http_info(**kwargs)

    def create_terraform_cloud_auth_persona_mapping(
        self,
        body: TerraformCloudAuthPersonaMappingCreateRequest,
    ) -> TerraformCloudAuthPersonaMappingResponse:
        """Create an HCP Terraform persona mapping.

        Create an HCP Terraform persona mapping. The mapping associates a Datadog user or service account with workload identity tokens from an HCP Terraform issuer whose ``sub`` claim matches ``sub_pattern``.

        The response includes the ``audience`` value to set as the ``TFC_WORKLOAD_IDENTITY_AUDIENCE_DATADOG`` environment variable in HCP Terraform. The API returns a 409 error if the pattern duplicates an existing mapping, or if it can match the same token as an existing mapping for a different account.

        :type body: TerraformCloudAuthPersonaMappingCreateRequest
        :rtype: TerraformCloudAuthPersonaMappingResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_terraform_cloud_auth_persona_mapping_endpoint.call_with_http_info(**kwargs)

    def delete_aws_cloud_auth_intake_mapping(
        self,
        intake_mapping_id: str,
    ) -> None:
        """Delete an AWS cloud authentication intake mapping.

        Delete an AWS cloud authentication intake mapping by ID.

        :param intake_mapping_id: The ID of the intake mapping
        :type intake_mapping_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["intake_mapping_id"] = intake_mapping_id

        return self._delete_aws_cloud_auth_intake_mapping_endpoint.call_with_http_info(**kwargs)

    def delete_aws_cloud_auth_persona_mapping(
        self,
        persona_mapping_id: str,
    ) -> None:
        """Delete an AWS cloud authentication persona mapping.

        Delete an AWS cloud authentication persona mapping by ID. This removes the association between an AWS IAM principal and a Datadog user.

        :param persona_mapping_id: The ID of the persona mapping
        :type persona_mapping_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["persona_mapping_id"] = persona_mapping_id

        return self._delete_aws_cloud_auth_persona_mapping_endpoint.call_with_http_info(**kwargs)

    def delete_git_hub_cloud_auth_intake_mapping(
        self,
        intake_mapping_id: str,
    ) -> None:
        """Delete a GitHub cloud auth intake mapping.

        Delete a GitHub cloud authentication intake mapping by ID. This removes a GitHub Actions OIDC principal's entitlement to request Datadog API keys.

        :param intake_mapping_id: The ID of the intake mapping
        :type intake_mapping_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["intake_mapping_id"] = intake_mapping_id

        return self._delete_git_hub_cloud_auth_intake_mapping_endpoint.call_with_http_info(**kwargs)

    def delete_git_hub_cloud_auth_persona_mapping(
        self,
        persona_mapping_id: str,
    ) -> None:
        """Delete a GitHub cloud auth persona mapping.

        Delete a GitHub cloud authentication persona mapping by ID. This removes the association between a GitHub Actions OIDC principal and a Datadog user.

        :param persona_mapping_id: The ID of the persona mapping
        :type persona_mapping_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["persona_mapping_id"] = persona_mapping_id

        return self._delete_git_hub_cloud_auth_persona_mapping_endpoint.call_with_http_info(**kwargs)

    def delete_oidc_cloud_auth_intake_mapping(
        self,
        intake_mapping_id: UUID,
    ) -> None:
        """Delete a Custom OIDC intake mapping.

        Delete a Custom OIDC intake mapping.

        :param intake_mapping_id: UUID of the Custom OIDC intake mapping.
        :type intake_mapping_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["intake_mapping_id"] = intake_mapping_id

        return self._delete_oidc_cloud_auth_intake_mapping_endpoint.call_with_http_info(**kwargs)

    def delete_oidc_cloud_auth_persona_mapping(
        self,
        persona_mapping_id: UUID,
    ) -> None:
        """Delete a Custom OIDC persona mapping.

        Delete a Custom OIDC persona mapping.

        :param persona_mapping_id: UUID of the Custom OIDC persona mapping.
        :type persona_mapping_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["persona_mapping_id"] = persona_mapping_id

        return self._delete_oidc_cloud_auth_persona_mapping_endpoint.call_with_http_info(**kwargs)

    def delete_oidc_cloud_auth_provider(
        self,
        provider_id: UUID,
    ) -> None:
        """Delete a Custom OIDC provider.

        Delete a Custom OIDC provider. Delete all persona and intake mappings referencing it first; otherwise the request returns a conflict.

        :param provider_id: UUID of the Custom OIDC provider.
        :type provider_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["provider_id"] = provider_id

        return self._delete_oidc_cloud_auth_provider_endpoint.call_with_http_info(**kwargs)

    def delete_terraform_cloud_auth_persona_mapping(
        self,
        persona_mapping_id: str,
    ) -> None:
        """Delete an HCP Terraform persona mapping.

        Delete an HCP Terraform persona mapping by ID. Workload identity tokens that matched only this mapping can no longer be exchanged.

        :param persona_mapping_id: The ID of the persona mapping
        :type persona_mapping_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["persona_mapping_id"] = persona_mapping_id

        return self._delete_terraform_cloud_auth_persona_mapping_endpoint.call_with_http_info(**kwargs)

    def get_aws_cloud_auth_intake_mapping(
        self,
        intake_mapping_id: str,
    ) -> AWSCloudAuthIntakeMappingResponse:
        """Get an AWS cloud authentication intake mapping.

        Get an AWS cloud authentication intake mapping by ID.

        :param intake_mapping_id: The ID of the intake mapping
        :type intake_mapping_id: str
        :rtype: AWSCloudAuthIntakeMappingResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["intake_mapping_id"] = intake_mapping_id

        return self._get_aws_cloud_auth_intake_mapping_endpoint.call_with_http_info(**kwargs)

    def get_aws_cloud_auth_persona_mapping(
        self,
        persona_mapping_id: str,
    ) -> AWSCloudAuthPersonaMappingResponse:
        """Get an AWS cloud authentication persona mapping.

        Get a specific AWS cloud authentication persona mapping by ID. This endpoint retrieves a single configured persona mapping that associates an AWS IAM principal with a Datadog user.

        :param persona_mapping_id: The ID of the persona mapping
        :type persona_mapping_id: str
        :rtype: AWSCloudAuthPersonaMappingResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["persona_mapping_id"] = persona_mapping_id

        return self._get_aws_cloud_auth_persona_mapping_endpoint.call_with_http_info(**kwargs)

    def get_git_hub_cloud_auth_intake_mapping(
        self,
        intake_mapping_id: str,
    ) -> GitHubCloudAuthIntakeMappingResponse:
        """Get a GitHub cloud authentication intake mapping.

        Get a specific GitHub cloud authentication intake mapping by ID. This endpoint retrieves a single configured intake mapping that entitles a matching GitHub Actions OIDC principal to request Datadog API keys.

        :param intake_mapping_id: The ID of the intake mapping
        :type intake_mapping_id: str
        :rtype: GitHubCloudAuthIntakeMappingResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["intake_mapping_id"] = intake_mapping_id

        return self._get_git_hub_cloud_auth_intake_mapping_endpoint.call_with_http_info(**kwargs)

    def get_git_hub_cloud_auth_persona_mapping(
        self,
        persona_mapping_id: str,
    ) -> GitHubCloudAuthPersonaMappingResponse:
        """Get a GitHub cloud authentication persona mapping.

        Get a specific GitHub cloud authentication persona mapping by ID. This endpoint retrieves a single configured persona mapping that associates a GitHub Actions OIDC principal with a Datadog user. The mapped principal can request an impersonation token.

        :param persona_mapping_id: The ID of the persona mapping
        :type persona_mapping_id: str
        :rtype: GitHubCloudAuthPersonaMappingResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["persona_mapping_id"] = persona_mapping_id

        return self._get_git_hub_cloud_auth_persona_mapping_endpoint.call_with_http_info(**kwargs)

    def get_oidc_cloud_auth_intake_mapping(
        self,
        intake_mapping_id: UUID,
    ) -> OIDCCloudAuthIntakeMappingResponse:
        """Get a Custom OIDC intake mapping.

        Get a Custom OIDC intake mapping by UUID.

        :param intake_mapping_id: UUID of the Custom OIDC intake mapping.
        :type intake_mapping_id: UUID
        :rtype: OIDCCloudAuthIntakeMappingResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["intake_mapping_id"] = intake_mapping_id

        return self._get_oidc_cloud_auth_intake_mapping_endpoint.call_with_http_info(**kwargs)

    def get_oidc_cloud_auth_persona_mapping(
        self,
        persona_mapping_id: UUID,
    ) -> OIDCCloudAuthPersonaMappingResponse:
        """Get a Custom OIDC persona mapping.

        Get a Custom OIDC persona mapping by UUID.

        :param persona_mapping_id: UUID of the Custom OIDC persona mapping.
        :type persona_mapping_id: UUID
        :rtype: OIDCCloudAuthPersonaMappingResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["persona_mapping_id"] = persona_mapping_id

        return self._get_oidc_cloud_auth_persona_mapping_endpoint.call_with_http_info(**kwargs)

    def get_oidc_cloud_auth_provider(
        self,
        provider_id: UUID,
    ) -> OIDCCloudAuthProviderResponse:
        """Get a Custom OIDC provider.

        Get a Custom OIDC provider by UUID.

        :param provider_id: UUID of the Custom OIDC provider.
        :type provider_id: UUID
        :rtype: OIDCCloudAuthProviderResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["provider_id"] = provider_id

        return self._get_oidc_cloud_auth_provider_endpoint.call_with_http_info(**kwargs)

    def get_terraform_cloud_auth_persona_mapping(
        self,
        persona_mapping_id: str,
    ) -> TerraformCloudAuthPersonaMappingResponse:
        """Get an HCP Terraform persona mapping.

        Get an HCP Terraform persona mapping by ID.

        :param persona_mapping_id: The ID of the persona mapping
        :type persona_mapping_id: str
        :rtype: TerraformCloudAuthPersonaMappingResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["persona_mapping_id"] = persona_mapping_id

        return self._get_terraform_cloud_auth_persona_mapping_endpoint.call_with_http_info(**kwargs)

    def list_aws_cloud_auth_intake_mappings(
        self,
    ) -> AWSCloudAuthIntakeMappingsResponse:
        """List AWS cloud authentication intake mappings.

        List AWS cloud authentication intake mappings configured for the organization.

        :rtype: AWSCloudAuthIntakeMappingsResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_aws_cloud_auth_intake_mappings_endpoint.call_with_http_info(**kwargs)

    def list_aws_cloud_auth_persona_mappings(
        self,
    ) -> AWSCloudAuthPersonaMappingsResponse:
        """List AWS cloud authentication persona mappings.

        List all AWS cloud authentication persona mappings. This endpoint retrieves all configured persona mappings that associate AWS IAM principals with Datadog users.

        :rtype: AWSCloudAuthPersonaMappingsResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_aws_cloud_auth_persona_mappings_endpoint.call_with_http_info(**kwargs)

    def list_git_hub_cloud_auth_intake_mappings(
        self,
    ) -> GitHubCloudAuthIntakeMappingsResponse:
        """List GitHub cloud authentication intake mappings.

        List all GitHub cloud authentication intake mappings. This endpoint retrieves all configured intake mappings that entitle matching GitHub Actions OIDC principals to request Datadog API keys.

        :rtype: GitHubCloudAuthIntakeMappingsResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_git_hub_cloud_auth_intake_mappings_endpoint.call_with_http_info(**kwargs)

    def list_git_hub_cloud_auth_persona_mappings(
        self,
    ) -> GitHubCloudAuthPersonaMappingsResponse:
        """List GitHub cloud authentication persona mappings.

        List all GitHub cloud authentication persona mappings. This endpoint retrieves all configured persona mappings that associate GitHub Actions OpenID Connect (OIDC) principals with Datadog users. Mapped principals can request impersonation tokens.

        :rtype: GitHubCloudAuthPersonaMappingsResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_git_hub_cloud_auth_persona_mappings_endpoint.call_with_http_info(**kwargs)

    def list_oidc_cloud_auth_intake_mappings(
        self,
    ) -> OIDCCloudAuthIntakeMappingsResponse:
        """List all Custom OIDC intake mappings.

        List all Custom OIDC intake mappings in the organization.

        :rtype: OIDCCloudAuthIntakeMappingsResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_oidc_cloud_auth_intake_mappings_endpoint.call_with_http_info(**kwargs)

    def list_oidc_cloud_auth_persona_mappings(
        self,
    ) -> OIDCCloudAuthPersonaMappingsResponse:
        """List all Custom OIDC persona mappings.

        List all Custom OIDC persona mappings in the organization.

        :rtype: OIDCCloudAuthPersonaMappingsResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_oidc_cloud_auth_persona_mappings_endpoint.call_with_http_info(**kwargs)

    def list_oidc_cloud_auth_providers(
        self,
    ) -> OIDCCloudAuthProvidersResponse:
        """List all Custom OIDC providers.

        List all Custom OIDC providers in the organization.

        :rtype: OIDCCloudAuthProvidersResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_oidc_cloud_auth_providers_endpoint.call_with_http_info(**kwargs)

    def list_terraform_cloud_auth_persona_mappings(
        self,
    ) -> TerraformCloudAuthPersonaMappingsResponse:
        """List HCP Terraform persona mappings.

        List all HCP Terraform persona mappings in the organization. Each mapping associates an HCP Terraform workload identity token issuer and ``sub`` claim pattern with a Datadog user or service account.

        :rtype: TerraformCloudAuthPersonaMappingsResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_terraform_cloud_auth_persona_mappings_endpoint.call_with_http_info(**kwargs)

    def update_aws_cloud_auth_intake_mapping(
        self,
        intake_mapping_id: str,
        body: AWSCloudAuthIntakeMappingUpdateRequest,
    ) -> AWSCloudAuthIntakeMappingResponse:
        """Update an AWS cloud authentication intake mapping.

        Update an existing AWS cloud authentication intake mapping. Supports updating ``arn_pattern`` and replacing the ``capabilities`` array; an empty list disables all workload capabilities. Supported capabilities are ``par_enrollment`` (Private Action Runner enrollment; adding or removing it, or changing ``arn_pattern`` while ``par_enrollment`` is enabled, additionally requires the ``on_prem_runner_write`` permission) and ``remote_config`` (ordinary Agent Remote Configuration, distinct from Remote Configuration Secrets; requires mapping write permission only). Private Action Runner requires Remote Configuration, so include ``remote_config`` when enabling ``par_enrollment``. If ``data.id`` is provided, it must match the ``intake_mapping_id`` path parameter (a mismatch returns ``400 Bad Request`` ). Removing a capability stops new workload token issuance for that capability once observed; already-issued workload tokens for that capability remain valid until expiry (up to 5 minutes), and this operation does not revoke previously enrolled runners.

        :param intake_mapping_id: The ID of the intake mapping
        :type intake_mapping_id: str
        :type body: AWSCloudAuthIntakeMappingUpdateRequest
        :rtype: AWSCloudAuthIntakeMappingResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["intake_mapping_id"] = intake_mapping_id

        kwargs["body"] = body

        return self._update_aws_cloud_auth_intake_mapping_endpoint.call_with_http_info(**kwargs)
