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


class ObservabilityPipelineGoogleCloudStorageDestinationArchiveSearch(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    _nullable = True

    @cached_property
    def openapi_types(_):
        return {
            "client_email": (str, none_type),
            "enabled": (bool, none_type),
            "project_id": (str, none_type),
            "reconciled_archive_record_id": (str, none_type),
        }

    attribute_map = {
        "client_email": "client_email",
        "enabled": "enabled",
        "project_id": "project_id",
        "reconciled_archive_record_id": "reconciledArchiveRecordId",
    }

    def __init__(
        self_,
        client_email: Union[str, none_type, UnsetType] = unset,
        enabled: Union[bool, none_type, UnsetType] = unset,
        project_id: Union[str, none_type, UnsetType] = unset,
        reconciled_archive_record_id: Union[str, none_type, UnsetType] = unset,
        **kwargs,
    ):
        """
        Archive Search settings for this Google Cloud Storage destination.
        The object and its fields are optional and accept null.
        The API matches field names case-insensitively and can return the names as submitted.
        Use the documented spelling with generated clients.

        :param client_email: The Google Cloud service account email for Archive Search.
        :type client_email: str, none_type, optional

        :param enabled: Whether Archive Search is enabled for this destination.
        :type enabled: bool, none_type, optional

        :param project_id: The Google Cloud project ID for Archive Search.
        :type project_id: str, none_type, optional

        :param reconciled_archive_record_id: The Datadog archive record ID for this destination.
        :type reconciled_archive_record_id: str, none_type, optional
        """
        if client_email is not unset:
            kwargs["client_email"] = client_email
        if enabled is not unset:
            kwargs["enabled"] = enabled
        if project_id is not unset:
            kwargs["project_id"] = project_id
        if reconciled_archive_record_id is not unset:
            kwargs["reconciled_archive_record_id"] = reconciled_archive_record_id
        super().__init__(kwargs)
