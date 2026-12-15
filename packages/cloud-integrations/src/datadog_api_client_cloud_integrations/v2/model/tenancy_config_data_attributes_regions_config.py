# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
    unset,
    UnsetType,
)


class TenancyConfigDataAttributesRegionsConfig(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "available": ([str], none_type),
            "disabled": ([str], none_type),
            "enabled": ([str], none_type),
        }

    attribute_map = {
        "available": "available",
        "disabled": "disabled",
        "enabled": "enabled",
    }

    def __init__(
        self_,
        available: Union[List[str], none_type, UnsetType] = unset,
        disabled: Union[List[str], none_type, UnsetType] = unset,
        enabled: Union[List[str], none_type, UnsetType] = unset,
        **kwargs,
    ):
        """
        Region configuration for an OCI tenancy, indicating which regions are available, enabled, or disabled for data collection.

        :param available: List of OCI regions available for data collection in the tenancy. Returns ``null`` when no regions are set.
        :type available: [str], none_type, optional

        :param disabled: List of OCI regions explicitly disabled for data collection. Returns ``null`` when no regions are set.
        :type disabled: [str], none_type, optional

        :param enabled: List of OCI regions enabled for data collection. Returns ``null`` when no regions are set.
        :type enabled: [str], none_type, optional
        """
        if available is not unset:
            kwargs["available"] = available
        if disabled is not unset:
            kwargs["disabled"] = disabled
        if enabled is not unset:
            kwargs["enabled"] = enabled
        super().__init__(kwargs)
