# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_cloud_cost_management.v2.model.recommendations_aggregate_function import (
        RecommendationsAggregateFunction,
    )
    from datadog_api_client_cloud_cost_management.v2.model.recommendations_aggregate_compute_type import (
        RecommendationsAggregateComputeType,
    )


class RecommendationsAggregateCompute(ModelNormal):
    validations = {
        "output": {
            "max_length": 128,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_cost_management.v2.model.recommendations_aggregate_function import (
            RecommendationsAggregateFunction,
        )
        from datadog_api_client_cloud_cost_management.v2.model.recommendations_aggregate_compute_type import (
            RecommendationsAggregateComputeType,
        )

        return {
            "aggregation": (RecommendationsAggregateFunction,),
            "expression": (str,),
            "interval": (str,),
            "output": (str,),
            "type": (RecommendationsAggregateComputeType,),
        }

    attribute_map = {
        "aggregation": "aggregation",
        "expression": "expression",
        "interval": "interval",
        "output": "output",
        "type": "type",
    }

    def __init__(
        self_,
        aggregation: RecommendationsAggregateFunction,
        expression: Union[str, UnsetType] = unset,
        interval: Union[str, UnsetType] = unset,
        output: Union[str, UnsetType] = unset,
        type: Union[RecommendationsAggregateComputeType, UnsetType] = unset,
        **kwargs,
    ):
        """
        A value to compute for each bucket.

        :param aggregation: Aggregation to compute. ``cardinality`` counts distinct values; ``pc75`` to ``pc99`` are percentiles.
        :type aggregation: RecommendationsAggregateFunction

        :param expression: Field to aggregate, for example ``@potential_daily_savings``. Required for every aggregation except
            ``count`` , where it can be omitted or set to ``*`` to count recommendations. Use ``cardinality`` of ``@id``
            to count distinct recommendations across generations.
        :type expression: str, optional

        :param interval: Width of each timeseries point, a whole number of days from ``1d`` to ``3650d`` , such as ``1d`` or ``7d``.
            Defaults to ``1d`` , where each point is one generation. A longer interval aggregates every generation
            it covers. A timeseries can have at most 100 points, and all timeseries computes in a request must
            use the same interval.
        :type interval: str, optional

        :param output: Name of the compute in each bucket's ``computes``. Defaults to ``c`` followed by the index of the
            compute ( ``c0`` , ``c1`` ). Names must be unique.
        :type output: str, optional

        :param type: ``total`` returns one value per bucket. ``timeseries`` returns one point per ``interval``. Defaults to
            ``timeseries`` when the time range holds more than one generation or ``interval`` is set, and to
            ``total`` otherwise.
        :type type: RecommendationsAggregateComputeType, optional
        """
        if expression is not unset:
            kwargs["expression"] = expression
        if interval is not unset:
            kwargs["interval"] = interval
        if output is not unset:
            kwargs["output"] = output
        if type is not unset:
            kwargs["type"] = type
        super().__init__(kwargs)

        self_.aggregation = aggregation
