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
    from datadog_api_client.v2.model.signal_grouping_strategy_configuration import SignalGroupingStrategyConfiguration
    from datadog_api_client.v2.model.signal_grouping_json_object import SignalGroupingJSONObject
    from datadog_api_client.v2.model.signal_grouping_strategy_definition import SignalGroupingStrategyDefinition
    from datadog_api_client.v2.model.signal_grouping_strategy_spec import SignalGroupingStrategySpec
    from datadog_api_client.v2.model.signal_grouping_strategy_type import SignalGroupingStrategyType


class SignalGroupingStrategyAttributes(ModelNormal):
    validations = {
        "version": {
            "inclusive_maximum": 2147483647,
            "inclusive_minimum": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.signal_grouping_strategy_configuration import (
            SignalGroupingStrategyConfiguration,
        )
        from datadog_api_client.v2.model.signal_grouping_json_object import SignalGroupingJSONObject
        from datadog_api_client.v2.model.signal_grouping_strategy_definition import SignalGroupingStrategyDefinition
        from datadog_api_client.v2.model.signal_grouping_strategy_spec import SignalGroupingStrategySpec
        from datadog_api_client.v2.model.signal_grouping_strategy_type import SignalGroupingStrategyType

        return {
            "configuration": (SignalGroupingStrategyConfiguration,),
            "configuration_schema": (SignalGroupingJSONObject,),
            "created_at": (datetime,),
            "created_by": (str,),
            "definition": (SignalGroupingStrategyDefinition,),
            "description": (str,),
            "long_description": (str,),
            "name": (str,),
            "spec": (SignalGroupingStrategySpec,),
            "strategy_type": (SignalGroupingStrategyType,),
            "updated_at": (datetime,),
            "updated_by": (str,),
            "version": (int,),
        }

    attribute_map = {
        "configuration": "configuration",
        "configuration_schema": "configuration_schema",
        "created_at": "created_at",
        "created_by": "created_by",
        "definition": "definition",
        "description": "description",
        "long_description": "long_description",
        "name": "name",
        "spec": "spec",
        "strategy_type": "strategy_type",
        "updated_at": "updated_at",
        "updated_by": "updated_by",
        "version": "version",
    }

    def __init__(
        self_,
        created_at: datetime,
        definition: SignalGroupingStrategyDefinition,
        description: str,
        long_description: str,
        name: str,
        strategy_type: SignalGroupingStrategyType,
        updated_at: datetime,
        configuration: Union[SignalGroupingStrategyConfiguration, UnsetType] = unset,
        configuration_schema: Union[SignalGroupingJSONObject, UnsetType] = unset,
        created_by: Union[str, UnsetType] = unset,
        spec: Union[SignalGroupingStrategySpec, UnsetType] = unset,
        updated_by: Union[str, UnsetType] = unset,
        version: Union[int, UnsetType] = unset,
        **kwargs,
    ):
        """
        The attributes of an effective signal grouping strategy.

        :param configuration: The effective configuration applied to a strategy.
        :type configuration: SignalGroupingStrategyConfiguration, optional

        :param configuration_schema: An object in a strategy configuration or configuration schema.
        :type configuration_schema: SignalGroupingJSONObject, optional

        :param created_at: When the strategy was created.
        :type created_at: datetime

        :param created_by: The user who created the user-defined strategy.
        :type created_by: str, optional

        :param definition: The resolved strategy definition.
        :type definition: SignalGroupingStrategyDefinition

        :param description: A description of how the strategy groups related security signals.
        :type description: str

        :param long_description: A detailed description of how the strategy groups related security signals. May be empty when the short description is enough.
        :type long_description: str

        :param name: The strategy name.
        :type name: str

        :param spec: The definition of a user-defined strategy, as written by the user.
        :type spec: SignalGroupingStrategySpec, optional

        :param strategy_type: The source of a signal grouping strategy.
        :type strategy_type: SignalGroupingStrategyType

        :param updated_at: When the strategy was last updated.
        :type updated_at: datetime

        :param updated_by: The user who last updated the user-defined strategy.
        :type updated_by: str, optional

        :param version: The stored strategy version, when the strategy is user-defined.
        :type version: int, optional
        """
        if configuration is not unset:
            kwargs["configuration"] = configuration
        if configuration_schema is not unset:
            kwargs["configuration_schema"] = configuration_schema
        if created_by is not unset:
            kwargs["created_by"] = created_by
        if spec is not unset:
            kwargs["spec"] = spec
        if updated_by is not unset:
            kwargs["updated_by"] = updated_by
        if version is not unset:
            kwargs["version"] = version
        super().__init__(kwargs)

        self_.created_at = created_at
        self_.definition = definition
        self_.description = description
        self_.long_description = long_description
        self_.name = name
        self_.strategy_type = strategy_type
        self_.updated_at = updated_at
