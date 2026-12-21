# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
    unset,
    UnsetType,
)


class AzureStorageDestinationArchiveSearch(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    _nullable = True

    @cached_property
    def openapi_types(_):
        return {
            "client_id": (str, none_type),
            "enabled": (bool, none_type),
            "reconciled_archive_record_id": (str, none_type),
            "storage_account": (str, none_type),
            "tenant_id": (str, none_type),
        }

    attribute_map = {
        "client_id": "client_id",
        "enabled": "enabled",
        "reconciled_archive_record_id": "reconciledArchiveRecordId",
        "storage_account": "storage_account",
        "tenant_id": "tenant_id",
    }

    def __init__(
        self_,
        client_id: Union[str, none_type, UnsetType] = unset,
        enabled: Union[bool, none_type, UnsetType] = unset,
        reconciled_archive_record_id: Union[str, none_type, UnsetType] = unset,
        storage_account: Union[str, none_type, UnsetType] = unset,
        tenant_id: Union[str, none_type, UnsetType] = unset,
        **kwargs,
    ):
        """
        Archive Search settings for this Azure Blob Storage destination.
        The object and its fields are optional and accept null.
        The API matches field names case-insensitively and can return the names as submitted.
        Use the documented spelling with generated clients.

        :param client_id: The Microsoft Entra application client ID for Archive Search.
        :type client_id: str, none_type, optional

        :param enabled: Whether Archive Search is enabled for this destination.
        :type enabled: bool, none_type, optional

        :param reconciled_archive_record_id: The Datadog archive record ID for this destination.
        :type reconciled_archive_record_id: str, none_type, optional

        :param storage_account: The Azure storage account name for Archive Search.
        :type storage_account: str, none_type, optional

        :param tenant_id: The Microsoft Entra tenant ID for Archive Search.
        :type tenant_id: str, none_type, optional
        """
        if client_id is not unset:
            kwargs["client_id"] = client_id
        if enabled is not unset:
            kwargs["enabled"] = enabled
        if reconciled_archive_record_id is not unset:
            kwargs["reconciled_archive_record_id"] = reconciled_archive_record_id
        if storage_account is not unset:
            kwargs["storage_account"] = storage_account
        if tenant_id is not unset:
            kwargs["tenant_id"] = tenant_id
        super().__init__(kwargs)
