# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
)


if TYPE_CHECKING:
    from datadog_api_client_rum.v2.model.rum_operation_journey_step import RUMOperationJourneyStep


class RUMOperationJourneyRum(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_rum.v2.model.rum_operation_journey_step import RUMOperationJourneyStep

        return {
            "rum_steps": ([RUMOperationJourneyStep], none_type),
        }

    attribute_map = {
        "rum_steps": "rum_steps",
    }

    def __init__(self_, rum_steps: Union[List[RUMOperationJourneyStep], none_type], **kwargs):
        """
        The definition of a RUM operation's journey, used to detect it from RUM events.

        :param rum_steps: The ordered list of steps composing the RUM journey.
            ``null`` when the operation has no steps. On create and update, ``null`` and an empty list are equivalent.
        :type rum_steps: [RUMOperationJourneyStep], none_type
        """
        super().__init__(kwargs)

        self_.rum_steps = rum_steps
