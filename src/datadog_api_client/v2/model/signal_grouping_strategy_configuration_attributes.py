# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.signal_grouping_json_object import SignalGroupingJSONObject


class SignalGroupingStrategyConfigurationAttributes(ModelNormal):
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
            "configuration_schema": (SignalGroupingJSONObject,),
            "created_at": (datetime,),
            "created_by": (str,),
            "default": (bool,),
            "updated_at": (datetime,),
            "updated_by": (str,),
            "values": (SignalGroupingJSONObject,),
            "version": (int,),
        }

    attribute_map = {
        "configuration_schema": "configuration_schema",
        "created_at": "created_at",
        "created_by": "created_by",
        "default": "default",
        "updated_at": "updated_at",
        "updated_by": "updated_by",
        "values": "values",
        "version": "version",
    }

    def __init__(
        self_,
        configuration_schema: SignalGroupingJSONObject,
        default: bool,
        values: SignalGroupingJSONObject,
        created_at: Union[datetime, UnsetType] = unset,
        created_by: Union[str, UnsetType] = unset,
        updated_at: Union[datetime, UnsetType] = unset,
        updated_by: Union[str, UnsetType] = unset,
        version: Union[int, UnsetType] = unset,
        **kwargs,
    ):
        """
        The effective strategy configuration and the schema that validates it.

        :param configuration_schema: An object in a strategy configuration or configuration schema.
        :type configuration_schema: SignalGroupingJSONObject

        :param created_at: When the stored configuration was created.
        :type created_at: datetime, optional

        :param created_by: The user who created the stored configuration.
        :type created_by: str, optional

        :param default: Whether the strategy uses its default configuration values.
        :type default: bool

        :param updated_at: When the stored configuration was last updated.
        :type updated_at: datetime, optional

        :param updated_by: The user who last updated the stored configuration.
        :type updated_by: str, optional

        :param values: An object in a strategy configuration or configuration schema.
        :type values: SignalGroupingJSONObject

        :param version: The stored configuration version, when an organization has customized the strategy.
        :type version: int, optional
        """
        if created_at is not unset:
            kwargs["created_at"] = created_at
        if created_by is not unset:
            kwargs["created_by"] = created_by
        if updated_at is not unset:
            kwargs["updated_at"] = updated_at
        if updated_by is not unset:
            kwargs["updated_by"] = updated_by
        if version is not unset:
            kwargs["version"] = version
        super().__init__(kwargs)

        self_.configuration_schema = configuration_schema
        self_.default = default
        self_.values = values
