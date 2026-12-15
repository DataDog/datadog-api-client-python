# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelComposed,
    cached_property,
)


class SLOSliSpec(ModelComposed):
    def __init__(self, **kwargs):
        """
        A generic SLI specification. This is used for time-slice and count-based (metric) SLOs only.

        :param time_slice: The time-slice condition, composed of 3 parts: 1. the metric timeseries query, 2. the comparator,
            and 3. the threshold. Optionally, a fourth part, the query interval, can be provided.
        :type time_slice: SLOTimeSliceCondition

        :param count: A count-based (metric) SLI specification, composed of three parts: the good events formula,
            the bad or total events formula, and the underlying queries.
            Exactly one of `total_events_formula` or `bad_events_formula` must be provided.
        :type count: SLOCountDefinition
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
        from datadog_api_client_service_level_objectives.v1.model.slo_time_slice_spec import SLOTimeSliceSpec
        from datadog_api_client_service_level_objectives.v1.model.slo_count_spec import SLOCountSpec

        return {
            "oneOf": [
                SLOTimeSliceSpec,
                SLOCountSpec,
            ],
        }
