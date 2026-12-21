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


class ObservabilityPipelineAmazonS3DestinationArchiveSearch(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    _nullable = True

    @cached_property
    def openapi_types(_):
        return {
            "access_key_id": (str, none_type),
            "account_id": (str, none_type),
            "enabled": (bool, none_type),
            "reconciled_archive_record_id": (str, none_type),
            "role_name": (str, none_type),
        }

    attribute_map = {
        "access_key_id": "access_key_id",
        "account_id": "account_id",
        "enabled": "enabled",
        "reconciled_archive_record_id": "reconciledArchiveRecordId",
        "role_name": "role_name",
    }

    def __init__(
        self_,
        access_key_id: Union[str, none_type, UnsetType] = unset,
        account_id: Union[str, none_type, UnsetType] = unset,
        enabled: Union[bool, none_type, UnsetType] = unset,
        reconciled_archive_record_id: Union[str, none_type, UnsetType] = unset,
        role_name: Union[str, none_type, UnsetType] = unset,
        **kwargs,
    ):
        """
        Archive Search settings for this Amazon S3 destination.
        The object and its fields are optional and accept null.
        The API matches field names case-insensitively and can return the names as submitted.
        Use the documented spelling with generated clients.

        :param access_key_id: The AWS access key ID for Archive Search.
        :type access_key_id: str, none_type, optional

        :param account_id: The AWS account ID for Archive Search.
        :type account_id: str, none_type, optional

        :param enabled: Whether Archive Search is enabled for this destination.
        :type enabled: bool, none_type, optional

        :param reconciled_archive_record_id: The Datadog archive record ID for this destination.
        :type reconciled_archive_record_id: str, none_type, optional

        :param role_name: The AWS IAM role name for Archive Search.
        :type role_name: str, none_type, optional
        """
        if access_key_id is not unset:
            kwargs["access_key_id"] = access_key_id
        if account_id is not unset:
            kwargs["account_id"] = account_id
        if enabled is not unset:
            kwargs["enabled"] = enabled
        if reconciled_archive_record_id is not unset:
            kwargs["reconciled_archive_record_id"] = reconciled_archive_record_id
        if role_name is not unset:
            kwargs["role_name"] = role_name
        super().__init__(kwargs)
