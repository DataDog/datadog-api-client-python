# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.signal_grouping_json_object import SignalGroupingJSONObject


class SignalGroupingStrategyConfigurationUpdateAttributes(ModelNormal):
    validations = {
        "version": {
            "inclusive_maximum": 2147483647,
            "inclusive_minimum": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.signal_grouping_json_object import SignalGroupingJSONObject

        return {
            "values": (SignalGroupingJSONObject,),
            "version": (int,),
        }

    attribute_map = {
        "values": "values",
        "version": "version",
    }

    def __init__(self_, values: SignalGroupingJSONObject, version: Union[int, UnsetType] = unset, **kwargs):
        """
        Values used to create or update a stored strategy configuration.

        :param values: An object in a strategy configuration or configuration schema.
        :type values: SignalGroupingJSONObject

        :param version: The current stored configuration version. Omit it to create the configuration, and send it to update the configuration. The API returns a 409 ``version_conflict`` error if it is omitted while a configuration exists, or if it does not match the stored version.
        :type version: int, optional
        """
        if version is not unset:
            kwargs["version"] = version
        super().__init__(kwargs)

        self_.values = values
