# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.experiments_holdout_metric_group_metric_v2 import (
        ExperimentsHoldoutMetricGroupMetricV2,
    )


class ExperimentsHoldoutMetricGroupV2(ModelNormal):
    validations = {
        "metrics": {
            "max_items": 100,
        },
        "name": {
            "max_length": 40,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.experiments_holdout_metric_group_metric_v2 import (
            ExperimentsHoldoutMetricGroupMetricV2,
        )

        return {
            "metrics": ([ExperimentsHoldoutMetricGroupMetricV2],),
            "name": (str,),
        }

    attribute_map = {
        "metrics": "metrics",
        "name": "name",
    }

    def __init__(
        self_,
        metrics: Union[List[ExperimentsHoldoutMetricGroupMetricV2], UnsetType] = unset,
        name: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Non-decision metric group configured on a holdout.

        :param metrics: Metrics in this group.
        :type metrics: [ExperimentsHoldoutMetricGroupMetricV2], optional

        :param name: Display name of the metric group.
        :type name: str, optional
        """
        if metrics is not unset:
            kwargs["metrics"] = metrics
        if name is not unset:
            kwargs["name"] = name
        super().__init__(kwargs)
