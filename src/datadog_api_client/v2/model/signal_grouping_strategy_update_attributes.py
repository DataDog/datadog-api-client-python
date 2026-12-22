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
    from datadog_api_client.v2.model.signal_grouping_strategy_spec import SignalGroupingStrategySpec
    from datadog_api_client.v2.model.signal_grouping_user_defined_strategy_type import (
        SignalGroupingUserDefinedStrategyType,
    )


class SignalGroupingStrategyUpdateAttributes(ModelNormal):
    validations = {
        "description": {
            "max_length": 500,
        },
        "name": {
            "max_length": 100,
            "min_length": 1,
        },
        "version": {
            "inclusive_maximum": 2147483647,
            "inclusive_minimum": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.signal_grouping_strategy_spec import SignalGroupingStrategySpec
        from datadog_api_client.v2.model.signal_grouping_user_defined_strategy_type import (
            SignalGroupingUserDefinedStrategyType,
        )

        return {
            "description": (str,),
            "name": (str,),
            "spec": (SignalGroupingStrategySpec,),
            "strategy_type": (SignalGroupingUserDefinedStrategyType,),
            "version": (int,),
        }

    attribute_map = {
        "description": "description",
        "name": "name",
        "spec": "spec",
        "strategy_type": "strategy_type",
        "version": "version",
    }

    def __init__(
        self_,
        version: int,
        description: Union[str, UnsetType] = unset,
        name: Union[str, UnsetType] = unset,
        spec: Union[SignalGroupingStrategySpec, UnsetType] = unset,
        strategy_type: Union[SignalGroupingUserDefinedStrategyType, UnsetType] = unset,
        **kwargs,
    ):
        """
        The attributes of a user-defined strategy to update. At least one of ``name`` , ``description`` or ``spec`` is required. ``spec`` replaces the stored spec as a whole. The API rejects explicit ``null`` values for ``strategy_type`` , ``name`` , ``description`` , ``spec`` , ``spec.related`` and ``spec.related.lookback``. ``definition`` is read-only, and sending it returns a 400 ``invalid_field`` error.

        :param description: A description of how the strategy groups related security signals. Leading and trailing spaces are removed.
        :type description: str, optional

        :param name: The strategy name. Leading and trailing spaces are removed.
        :type name: str, optional

        :param spec: The definition of a user-defined strategy, as written by the user.
        :type spec: SignalGroupingStrategySpec, optional

        :param strategy_type: The strategy type. Only ``user_defined`` is accepted.
        :type strategy_type: SignalGroupingUserDefinedStrategyType, optional

        :param version: The current stored strategy version.
        :type version: int
        """
        if description is not unset:
            kwargs["description"] = description
        if name is not unset:
            kwargs["name"] = name
        if spec is not unset:
            kwargs["spec"] = spec
        if strategy_type is not unset:
            kwargs["strategy_type"] = strategy_type
        super().__init__(kwargs)

        self_.version = version
