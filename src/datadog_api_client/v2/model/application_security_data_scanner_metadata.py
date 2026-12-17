# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class ApplicationSecurityDataScannerMetadata(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "added_at": (int,),
            "added_by": (str,),
            "added_by_name": (str,),
            "modified_at": (int,),
            "modified_by": (str,),
            "modified_by_name": (str,),
        }

    attribute_map = {
        "added_at": "added_at",
        "added_by": "added_by",
        "added_by_name": "added_by_name",
        "modified_at": "modified_at",
        "modified_by": "modified_by",
        "modified_by_name": "modified_by_name",
    }

    def __init__(
        self_,
        added_at: Union[int, UnsetType] = unset,
        added_by: Union[str, UnsetType] = unset,
        added_by_name: Union[str, UnsetType] = unset,
        modified_at: Union[int, UnsetType] = unset,
        modified_by: Union[str, UnsetType] = unset,
        modified_by_name: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Who added and last modified the API data scanner, and when. Read-only.

        :param added_at: When the scanner was added, in milliseconds since the Unix epoch (UTC).
        :type added_at: int, optional

        :param added_by: The handle of the user who added the scanner.
        :type added_by: str, optional

        :param added_by_name: The name of the user who added the scanner.
        :type added_by_name: str, optional

        :param modified_at: When the scanner was last modified, in milliseconds since the Unix epoch (UTC).
        :type modified_at: int, optional

        :param modified_by: The handle of the user who last modified the scanner.
        :type modified_by: str, optional

        :param modified_by_name: The name of the user who last modified the scanner.
        :type modified_by_name: str, optional
        """
        if added_at is not unset:
            kwargs["added_at"] = added_at
        if added_by is not unset:
            kwargs["added_by"] = added_by
        if added_by_name is not unset:
            kwargs["added_by_name"] = added_by_name
        if modified_at is not unset:
            kwargs["modified_at"] = modified_at
        if modified_by is not unset:
            kwargs["modified_by"] = modified_by
        if modified_by_name is not unset:
            kwargs["modified_by_name"] = modified_by_name
        super().__init__(kwargs)
