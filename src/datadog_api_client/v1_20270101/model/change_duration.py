# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class ChangeDuration(ModelComposed):
    def __init__(self, **kwargs):
        """
        Specifies the duration of the comparison period used to retrieve past data.
        This defines how far back in time the comparison should look.

        If the ``type`` is set to ``'custom_timeframe'`` , then the ``custom_timeframe`` field
        must also be provided to define the specific comparison range.

        :param custom_timeframe: Fixed Span2.
        :type custom_timeframe: FixedSpan2

        :param type: Type discriminator.
        :type type: ChangeDurationCustomTimeframeType
        """
        super().__init__(kwargs)

    @cached_property
    def _composed_schemas(_):
        # we need this here to make our import statements work
        # we must store _composed_schemas in here so the code is only run
        # when we invoke this method. If we kept this at the class
        # level we would get an error because the class level
        # code would be run when this module is imported, and these composed
        # classes don't exist yet because their module has not finished
        # loading
        from datadog_api_client.v1_20270101.model.change_duration_custom_timeframe import ChangeDurationCustomTimeframe
        from datadog_api_client.v1_20270101.model.change_duration_type import ChangeDurationType

        return {
            "oneOf": [
                ChangeDurationCustomTimeframe,
                ChangeDurationType,
            ],
        }
