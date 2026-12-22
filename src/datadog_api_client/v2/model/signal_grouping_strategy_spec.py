# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.signal_grouping_strategy_spec_key_part import SignalGroupingStrategySpecKeyPart
    from datadog_api_client.v2.model.signal_grouping_related_signals import SignalGroupingRelatedSignals
    from datadog_api_client.v2.model.signal_grouping_signal_selection import SignalGroupingSignalSelection


class SignalGroupingStrategySpec(ModelNormal):
    validations = {
        "condition": {
            "max_length": 1000,
            "min_length": 1,
        },
        "key_parts": {
            "max_items": 10,
            "min_items": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.signal_grouping_strategy_spec_key_part import SignalGroupingStrategySpecKeyPart
        from datadog_api_client.v2.model.signal_grouping_related_signals import SignalGroupingRelatedSignals
        from datadog_api_client.v2.model.signal_grouping_signal_selection import SignalGroupingSignalSelection

        return {
            "condition": (str,),
            "key_parts": ([SignalGroupingStrategySpecKeyPart],),
            "related": (SignalGroupingRelatedSignals,),
            "triggering": (SignalGroupingSignalSelection,),
        }

    attribute_map = {
        "condition": "condition",
        "key_parts": "key_parts",
        "related": "related",
        "triggering": "triggering",
    }

    def __init__(
        self_,
        condition: str,
        key_parts: List[SignalGroupingStrategySpecKeyPart],
        related: SignalGroupingRelatedSignals,
        triggering: SignalGroupingSignalSelection,
        **kwargs,
    ):
        """
        The definition of a user-defined strategy, as written by the user.

        :param condition: The key parts that related security signals must share with the triggering security signal, written as key part names joined with ``AND`` and ``OR`` , such as ``(user OR host) AND domain``. Operators are uppercase, and a space between two names means ``AND``. ``AND`` takes precedence over ``OR``. Parentheses nest up to 3 levels, with up to 20 terms in total. The condition must use every key part defined in ``key_parts`` , and no others. Use up to 1000 characters.
        :type condition: str

        :param key_parts: Values extracted from security signals to group them. Each key part name must be unique.
        :type key_parts: [SignalGroupingStrategySpecKeyPart]

        :param related: The security signals that can join a group.
        :type related: SignalGroupingRelatedSignals

        :param triggering: The security signals that can start a group.
        :type triggering: SignalGroupingSignalSelection
        """
        super().__init__(kwargs)

        self_.condition = condition
        self_.key_parts = key_parts
        self_.related = related
        self_.triggering = triggering
