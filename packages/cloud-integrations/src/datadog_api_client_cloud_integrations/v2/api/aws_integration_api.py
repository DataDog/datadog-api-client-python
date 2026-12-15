# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Any, Dict, Union

from datadog_api_client_core.api_client import ApiClient, Endpoint as _Endpoint, package_user_agent
from datadog_api_client_core.configuration import Configuration
from datadog_api_client_core.model_utils import (
    UnsetType,
    unset,
)
from datadog_api_client_cloud_integrations.v2.model.aws_accounts_response import AWSAccountsResponse
from datadog_api_client_cloud_integrations.v2.model.aws_account_response import AWSAccountResponse
from datadog_api_client_cloud_integrations.v2.model.aws_account_create_request import AWSAccountCreateRequest
from datadog_api_client_cloud_integrations.v2.model.aws_account_update_request import AWSAccountUpdateRequest
from datadog_api_client_cloud_integrations.v2.model.aws_ccm_config_response import AWSCcmConfigResponse
from datadog_api_client_cloud_integrations.v2.model.aws_ccm_config_request import AWSCcmConfigRequest
from datadog_api_client_cloud_integrations.v2.model.aws_metric_name_filter_preview_response import (
    AWSMetricNameFilterPreviewResponse,
)
from datadog_api_client_cloud_integrations.v2.model.aws_metric_name_filter_preview_request import (
    AWSMetricNameFilterPreviewRequest,
)
from datadog_api_client_cloud_integrations.v2.model.aws_namespaces_response import AWSNamespacesResponse
from datadog_api_client_cloud_integrations.v2.model.aws_event_bridge_delete_response import AWSEventBridgeDeleteResponse
from datadog_api_client_cloud_integrations.v2.model.aws_event_bridge_delete_request import AWSEventBridgeDeleteRequest
from datadog_api_client_cloud_integrations.v2.model.aws_event_bridge_list_response import AWSEventBridgeListResponse
from datadog_api_client_cloud_integrations.v2.model.aws_event_bridge_create_response import AWSEventBridgeCreateResponse
from datadog_api_client_cloud_integrations.v2.model.aws_event_bridge_create_request import AWSEventBridgeCreateRequest
from datadog_api_client_cloud_integrations.v2.model.aws_new_external_id_response import AWSNewExternalIDResponse
from datadog_api_client_cloud_integrations.v2.model.aws_integration_iam_permissions_response import (
    AWSIntegrationIamPermissionsResponse,
)
from datadog_api_client_cloud_integrations.v2.model.aws_ccm_config_validation_response import (
    AWSCcmConfigValidationResponse,
)
from datadog_api_client_cloud_integrations.v2.model.aws_ccm_config_validation_request import (
    AWSCcmConfigValidationRequest,
)
from datadog_api_client_cloud_integrations.v2.model.aws_managed_policy_validation_response import (
    AWSManagedPolicyValidationResponse,
)
from datadog_api_client_cloud_integrations.v2.model.aws_managed_policy_validation_request import (
    AWSManagedPolicyValidationRequest,
)
from datadog_api_client_cloud_integrations.version import __version__

_USER_AGENT = package_user_agent("cloud-integrations", __version__)


class AWSIntegrationApi:
    """
    Configure your Datadog-AWS integration directly through the Datadog API.
    For more information, see the `AWS integration page <https://docs.datadoghq.com/integrations/amazon_web_services>`_.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._create_aws_account_endpoint = _Endpoint(
            settings={
                "response_type": (AWSAccountResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration/aws/accounts",
                "operation_id": "create_aws_account",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (AWSAccountCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_aws_account_ccm_config_endpoint = _Endpoint(
            settings={
                "response_type": (AWSCcmConfigResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration/aws/accounts/{aws_account_config_id}/ccm_config",
                "operation_id": "create_aws_account_ccm_config",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "aws_account_config_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "aws_account_config_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (AWSCcmConfigRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_aws_event_bridge_source_endpoint = _Endpoint(
            settings={
                "response_type": (AWSEventBridgeCreateResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration/aws/event_bridge",
                "operation_id": "create_aws_event_bridge_source",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (AWSEventBridgeCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_new_aws_external_id_endpoint = _Endpoint(
            settings={
                "response_type": (AWSNewExternalIDResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration/aws/generate_new_external_id",
                "operation_id": "create_new_aws_external_id",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._delete_aws_account_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration/aws/accounts/{aws_account_config_id}",
                "operation_id": "delete_aws_account",
                "http_method": "DELETE",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "aws_account_config_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "aws_account_config_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_aws_account_ccm_config_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration/aws/accounts/{aws_account_config_id}/ccm_config",
                "operation_id": "delete_aws_account_ccm_config",
                "http_method": "DELETE",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "aws_account_config_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "aws_account_config_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_aws_event_bridge_source_endpoint = _Endpoint(
            settings={
                "response_type": (AWSEventBridgeDeleteResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration/aws/event_bridge",
                "operation_id": "delete_aws_event_bridge_source",
                "http_method": "DELETE",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (AWSEventBridgeDeleteRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._get_aws_account_endpoint = _Endpoint(
            settings={
                "response_type": (AWSAccountResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration/aws/accounts/{aws_account_config_id}",
                "operation_id": "get_aws_account",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "aws_account_config_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "aws_account_config_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_aws_account_ccm_config_endpoint = _Endpoint(
            settings={
                "response_type": (AWSCcmConfigResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration/aws/accounts/{aws_account_config_id}/ccm_config",
                "operation_id": "get_aws_account_ccm_config",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "aws_account_config_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "aws_account_config_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_aws_integration_iam_permissions_endpoint = _Endpoint(
            settings={
                "response_type": (AWSIntegrationIamPermissionsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration/aws/iam_permissions",
                "operation_id": "get_aws_integration_iam_permissions",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_aws_integration_iam_permissions_resource_collection_endpoint = _Endpoint(
            settings={
                "response_type": (AWSIntegrationIamPermissionsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration/aws/iam_permissions/resource_collection",
                "operation_id": "get_aws_integration_iam_permissions_resource_collection",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_aws_integration_iam_permissions_standard_endpoint = _Endpoint(
            settings={
                "response_type": (AWSIntegrationIamPermissionsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration/aws/iam_permissions/standard",
                "operation_id": "get_aws_integration_iam_permissions_standard",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_aws_metric_name_filter_preview_endpoint = _Endpoint(
            settings={
                "response_type": (AWSMetricNameFilterPreviewResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration/aws/accounts/{aws_account_config_id}/metric_name_filter_preview",
                "operation_id": "get_aws_metric_name_filter_preview",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "aws_account_config_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "aws_account_config_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_aws_accounts_endpoint = _Endpoint(
            settings={
                "response_type": (AWSAccountsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration/aws/accounts",
                "operation_id": "list_aws_accounts",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "aws_account_id": {
                    "openapi_types": (str,),
                    "attribute": "aws_account_id",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_aws_event_bridge_sources_endpoint = _Endpoint(
            settings={
                "response_type": (AWSEventBridgeListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration/aws/event_bridge",
                "operation_id": "list_aws_event_bridge_sources",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_aws_namespaces_endpoint = _Endpoint(
            settings={
                "response_type": (AWSNamespacesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration/aws/available_namespaces",
                "operation_id": "list_aws_namespaces",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._preview_aws_metric_name_filter_endpoint = _Endpoint(
            settings={
                "response_type": (AWSMetricNameFilterPreviewResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration/aws/accounts/{aws_account_config_id}/metric_name_filter_preview",
                "operation_id": "preview_aws_metric_name_filter",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "aws_account_config_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "aws_account_config_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (AWSMetricNameFilterPreviewRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_aws_account_endpoint = _Endpoint(
            settings={
                "response_type": (AWSAccountResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration/aws/accounts/{aws_account_config_id}",
                "operation_id": "update_aws_account",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "aws_account_config_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "aws_account_config_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (AWSAccountUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_aws_account_ccm_config_endpoint = _Endpoint(
            settings={
                "response_type": (AWSCcmConfigResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration/aws/accounts/{aws_account_config_id}/ccm_config",
                "operation_id": "update_aws_account_ccm_config",
                "http_method": "PATCH",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "aws_account_config_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "aws_account_config_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (AWSCcmConfigRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._validate_awsccm_config_endpoint = _Endpoint(
            settings={
                "response_type": (AWSCcmConfigValidationResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration/aws/validate_ccm_config",
                "operation_id": "validate_awsccm_config",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (AWSCcmConfigValidationRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._validate_aws_managed_policy_endpoint = _Endpoint(
            settings={
                "response_type": (AWSManagedPolicyValidationResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration/aws/validate_managed_policy",
                "operation_id": "validate_aws_managed_policy",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (AWSManagedPolicyValidationRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

    def create_aws_account(
        self,
        body: AWSAccountCreateRequest,
    ) -> AWSAccountResponse:
        """Create an AWS integration.

        Create a new AWS Account Integration Config.

        :type body: AWSAccountCreateRequest
        :rtype: AWSAccountResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_aws_account_endpoint.call_with_http_info(**kwargs)

    def create_aws_account_ccm_config(
        self,
        aws_account_config_id: str,
        body: AWSCcmConfigRequest,
    ) -> AWSCcmConfigResponse:
        """Create AWS CCM config.

        Create the Cloud Cost Management config for an AWS Account Integration Config using Cost and Usage Report
        (CUR) 2.0 by config ID.

        :param aws_account_config_id: Unique Datadog ID of the AWS Account Integration Config. To get the config ID for an account, use the
            `List all AWS integrations <https://docs.datadoghq.com/api/latest/aws-integration/#list-all-aws-integrations>`_
            endpoint and query by AWS Account ID.
        :type aws_account_config_id: str
        :param body: Create a Cloud Cost Management config for an AWS Account Integration Config.
        :type body: AWSCcmConfigRequest
        :rtype: AWSCcmConfigResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["aws_account_config_id"] = aws_account_config_id

        kwargs["body"] = body

        return self._create_aws_account_ccm_config_endpoint.call_with_http_info(**kwargs)

    def create_aws_event_bridge_source(
        self,
        body: AWSEventBridgeCreateRequest,
    ) -> AWSEventBridgeCreateResponse:
        """Create an Amazon EventBridge source.

        Create an Amazon EventBridge source.

        :param body: Create an Amazon EventBridge source for an AWS account with a given name and region.
        :type body: AWSEventBridgeCreateRequest
        :rtype: AWSEventBridgeCreateResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_aws_event_bridge_source_endpoint.call_with_http_info(**kwargs)

    def create_new_aws_external_id(
        self,
    ) -> AWSNewExternalIDResponse:
        """Generate a new external ID.

        Generate a new external ID for AWS role-based authentication.

        :rtype: AWSNewExternalIDResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._create_new_aws_external_id_endpoint.call_with_http_info(**kwargs)

    def delete_aws_account(
        self,
        aws_account_config_id: str,
    ) -> None:
        """Delete an AWS integration.

        Delete an AWS Account Integration Config by config ID.

        :param aws_account_config_id: Unique Datadog ID of the AWS Account Integration Config. To get the config ID for an account, use the
            `List all AWS integrations <https://docs.datadoghq.com/api/latest/aws-integration/#list-all-aws-integrations>`_
            endpoint and query by AWS Account ID.
        :type aws_account_config_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["aws_account_config_id"] = aws_account_config_id

        return self._delete_aws_account_endpoint.call_with_http_info(**kwargs)

    def delete_aws_account_ccm_config(
        self,
        aws_account_config_id: str,
    ) -> None:
        """Delete AWS CCM config.

        Delete the Cloud Cost Management config for an AWS Account Integration Config using Cost and Usage Report
        (CUR) 2.0 by config ID.

        :param aws_account_config_id: Unique Datadog ID of the AWS Account Integration Config. To get the config ID for an account, use the
            `List all AWS integrations <https://docs.datadoghq.com/api/latest/aws-integration/#list-all-aws-integrations>`_
            endpoint and query by AWS Account ID.
        :type aws_account_config_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["aws_account_config_id"] = aws_account_config_id

        return self._delete_aws_account_ccm_config_endpoint.call_with_http_info(**kwargs)

    def delete_aws_event_bridge_source(
        self,
        body: AWSEventBridgeDeleteRequest,
    ) -> AWSEventBridgeDeleteResponse:
        """Delete an Amazon EventBridge source.

        Delete an Amazon EventBridge source.

        :param body: Delete the Amazon EventBridge source with the given name, region, and associated AWS account.
        :type body: AWSEventBridgeDeleteRequest
        :rtype: AWSEventBridgeDeleteResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._delete_aws_event_bridge_source_endpoint.call_with_http_info(**kwargs)

    def get_aws_account(
        self,
        aws_account_config_id: str,
    ) -> AWSAccountResponse:
        """Get an AWS integration by config ID.

        Get an AWS Account Integration Config by config ID.

        :param aws_account_config_id: Unique Datadog ID of the AWS Account Integration Config. To get the config ID for an account, use the
            `List all AWS integrations <https://docs.datadoghq.com/api/latest/aws-integration/#list-all-aws-integrations>`_
            endpoint and query by AWS Account ID.
        :type aws_account_config_id: str
        :rtype: AWSAccountResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["aws_account_config_id"] = aws_account_config_id

        return self._get_aws_account_endpoint.call_with_http_info(**kwargs)

    def get_aws_account_ccm_config(
        self,
        aws_account_config_id: str,
    ) -> AWSCcmConfigResponse:
        """Get AWS CCM config.

        Get the Cloud Cost Management config for an AWS Account Integration Config using Cost and Usage Report
        (CUR) 2.0 by config ID.

        :param aws_account_config_id: Unique Datadog ID of the AWS Account Integration Config. To get the config ID for an account, use the
            `List all AWS integrations <https://docs.datadoghq.com/api/latest/aws-integration/#list-all-aws-integrations>`_
            endpoint and query by AWS Account ID.
        :type aws_account_config_id: str
        :rtype: AWSCcmConfigResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["aws_account_config_id"] = aws_account_config_id

        return self._get_aws_account_ccm_config_endpoint.call_with_http_info(**kwargs)

    def get_aws_integration_iam_permissions(
        self,
    ) -> AWSIntegrationIamPermissionsResponse:
        """Get AWS integration IAM permissions.

        Get all AWS IAM permissions required for the AWS integration.

        :rtype: AWSIntegrationIamPermissionsResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._get_aws_integration_iam_permissions_endpoint.call_with_http_info(**kwargs)

    def get_aws_integration_iam_permissions_resource_collection(
        self,
    ) -> AWSIntegrationIamPermissionsResponse:
        """Get resource collection IAM permissions.

        Get all resource collection AWS IAM permissions required for the AWS integration.

        :rtype: AWSIntegrationIamPermissionsResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._get_aws_integration_iam_permissions_resource_collection_endpoint.call_with_http_info(**kwargs)

    def get_aws_integration_iam_permissions_standard(
        self,
    ) -> AWSIntegrationIamPermissionsResponse:
        """Get AWS integration standard IAM permissions.

        Get all standard AWS IAM permissions required for the AWS integration.

        :rtype: AWSIntegrationIamPermissionsResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._get_aws_integration_iam_permissions_standard_endpoint.call_with_http_info(**kwargs)

    def get_aws_metric_name_filter_preview(
        self,
        aws_account_config_id: str,
    ) -> AWSMetricNameFilterPreviewResponse:
        """Get AWS metric name filter preview.

        Preview which collected CloudWatch metrics would be filtered by the account's saved metric name filters.

        :param aws_account_config_id: Unique Datadog ID of the AWS Account Integration Config. To get the config ID for an account, use the
            `List all AWS integrations <https://docs.datadoghq.com/api/latest/aws-integration/#list-all-aws-integrations>`_
            endpoint and query by AWS Account ID.
        :type aws_account_config_id: str
        :rtype: AWSMetricNameFilterPreviewResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["aws_account_config_id"] = aws_account_config_id

        return self._get_aws_metric_name_filter_preview_endpoint.call_with_http_info(**kwargs)

    def list_aws_accounts(
        self,
        *,
        aws_account_id: Union[str, UnsetType] = unset,
    ) -> AWSAccountsResponse:
        """List all AWS integrations.

        Get a list of AWS Account Integration Configs.

        :param aws_account_id: Optional query parameter to filter accounts by AWS Account ID.
            If not provided, all accounts are returned.
        :type aws_account_id: str, optional
        :rtype: AWSAccountsResponse
        """
        kwargs: Dict[str, Any] = {}
        if aws_account_id is not unset:
            kwargs["aws_account_id"] = aws_account_id

        return self._list_aws_accounts_endpoint.call_with_http_info(**kwargs)

    def list_aws_event_bridge_sources(
        self,
    ) -> AWSEventBridgeListResponse:
        """Get all Amazon EventBridge sources.

        Get all Amazon EventBridge sources.

        :rtype: AWSEventBridgeListResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_aws_event_bridge_sources_endpoint.call_with_http_info(**kwargs)

    def list_aws_namespaces(
        self,
    ) -> AWSNamespacesResponse:
        """List available namespaces.

        Get a list of available AWS CloudWatch namespaces that can send metrics to Datadog.

        :rtype: AWSNamespacesResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_aws_namespaces_endpoint.call_with_http_info(**kwargs)

    def preview_aws_metric_name_filter(
        self,
        aws_account_config_id: str,
        body: AWSMetricNameFilterPreviewRequest,
    ) -> AWSMetricNameFilterPreviewResponse:
        """Preview AWS metric name filter.

        Preview which collected CloudWatch metrics would be filtered by the supplied metric name filters.
        The filters are not persisted.

        :param aws_account_config_id: Unique Datadog ID of the AWS Account Integration Config. To get the config ID for an account, use the
            `List all AWS integrations <https://docs.datadoghq.com/api/latest/aws-integration/#list-all-aws-integrations>`_
            endpoint and query by AWS Account ID.
        :type aws_account_config_id: str
        :param body: The metric name filters to preview.
        :type body: AWSMetricNameFilterPreviewRequest
        :rtype: AWSMetricNameFilterPreviewResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["aws_account_config_id"] = aws_account_config_id

        kwargs["body"] = body

        return self._preview_aws_metric_name_filter_endpoint.call_with_http_info(**kwargs)

    def update_aws_account(
        self,
        aws_account_config_id: str,
        body: AWSAccountUpdateRequest,
    ) -> AWSAccountResponse:
        """Update an AWS integration.

        Update an AWS Account Integration Config by config ID.

        :param aws_account_config_id: Unique Datadog ID of the AWS Account Integration Config. To get the config ID for an account, use the
            `List all AWS integrations <https://docs.datadoghq.com/api/latest/aws-integration/#list-all-aws-integrations>`_
            endpoint and query by AWS Account ID.
        :type aws_account_config_id: str
        :type body: AWSAccountUpdateRequest
        :rtype: AWSAccountResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["aws_account_config_id"] = aws_account_config_id

        kwargs["body"] = body

        return self._update_aws_account_endpoint.call_with_http_info(**kwargs)

    def update_aws_account_ccm_config(
        self,
        aws_account_config_id: str,
        body: AWSCcmConfigRequest,
    ) -> AWSCcmConfigResponse:
        """Update AWS CCM config.

        Update the Cloud Cost Management config for an AWS Account Integration Config using Cost and Usage Report
        (CUR) 2.0 by config ID.

        :param aws_account_config_id: Unique Datadog ID of the AWS Account Integration Config. To get the config ID for an account, use the
            `List all AWS integrations <https://docs.datadoghq.com/api/latest/aws-integration/#list-all-aws-integrations>`_
            endpoint and query by AWS Account ID.
        :type aws_account_config_id: str
        :param body: Update a Cloud Cost Management config for an AWS Account Integration Config.
        :type body: AWSCcmConfigRequest
        :rtype: AWSCcmConfigResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["aws_account_config_id"] = aws_account_config_id

        kwargs["body"] = body

        return self._update_aws_account_ccm_config_endpoint.call_with_http_info(**kwargs)

    def validate_awsccm_config(
        self,
        body: AWSCcmConfigValidationRequest,
    ) -> AWSCcmConfigValidationResponse:
        """Validate AWS CCM config.

        Validate a Cloud Cost Management config for an AWS account using Cost and Usage Report
        (CUR) 2.0 against Datadog's ingest requirements without persisting it.

        :param body: Validate a Cloud Cost Management config for an AWS account integration config.
        :type body: AWSCcmConfigValidationRequest
        :rtype: AWSCcmConfigValidationResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._validate_awsccm_config_endpoint.call_with_http_info(**kwargs)

    def validate_aws_managed_policy(
        self,
        body: AWSManagedPolicyValidationRequest,
    ) -> AWSManagedPolicyValidationResponse:
        """Validate AWS managed policy.

        Check whether an AWS managed IAM policy, such as ``SecurityAudit`` , is attached to the IAM role
        or IAM user that Datadog uses for an AWS account integration. The check runs live against AWS
        and does not change the integration.

        A ``status`` of ``VALIDATION_STATUS_CREDENTIAL_ERROR`` or ``VALIDATION_STATUS_PERMISSION_ERROR`` means
        Datadog could not complete the check, not that the policy is missing.

        :param body: The AWS account and the managed policy to check.
        :type body: AWSManagedPolicyValidationRequest
        :rtype: AWSManagedPolicyValidationResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._validate_aws_managed_policy_endpoint.call_with_http_info(**kwargs)
