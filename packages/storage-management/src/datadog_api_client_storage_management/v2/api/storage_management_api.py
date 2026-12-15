# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Any, Dict

from datadog_api_client_core.api_client import ApiClient, Endpoint as _Endpoint, package_user_agent
from datadog_api_client_core.configuration import Configuration
from datadog_api_client_storage_management.v2.model.cloud_inventory_sync_config_response import (
    CloudInventorySyncConfigResponse,
)
from datadog_api_client_storage_management.v2.model.upsert_cloud_inventory_sync_config_request import (
    UpsertCloudInventorySyncConfigRequest,
)
from datadog_api_client_storage_management.version import __version__

_USER_AGENT = package_user_agent("storage-management", __version__)


class StorageManagementApi:
    """
    Enable Storage Management for S3 buckets, GCS buckets, and Azure containers. Each configuration registers the destination that holds inventory reports for the storage being monitored.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._delete_sync_config_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cloudinventoryservice/syncconfigs/{id}",
                "operation_id": "delete_sync_config",
                "http_method": "DELETE",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._upsert_sync_config_endpoint = _Endpoint(
            settings={
                "response_type": (CloudInventorySyncConfigResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cloudinventoryservice/syncconfigs",
                "operation_id": "upsert_sync_config",
                "http_method": "PUT",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (UpsertCloudInventorySyncConfigRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

    def delete_sync_config(
        self,
        id: str,
    ) -> None:
        """Delete a Storage Management configuration.

        Delete a Storage Management configuration by its unique identifier. Deleting a configuration stops inventory file synchronization for the associated cloud account.

        :param id: Unique identifier of the Storage Management configuration.
        :type id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["id"] = id

        return self._delete_sync_config_endpoint.call_with_http_info(**kwargs)

    def upsert_sync_config(
        self,
        body: UpsertCloudInventorySyncConfigRequest,
    ) -> CloudInventorySyncConfigResponse:
        """Enable Storage Management for a bucket.

        Enable Storage Management for an S3 bucket, GCS bucket, or Azure container by registering the destination that holds its inventory reports. Set ``data.id`` to the cloud provider ( ``aws`` , ``gcp`` , or ``azure`` ) and provide the matching settings under data.attributes. Calling this endpoint with the same provider replaces the existing configuration.

        :type body: UpsertCloudInventorySyncConfigRequest
        :rtype: CloudInventorySyncConfigResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._upsert_sync_config_endpoint.call_with_http_info(**kwargs)
