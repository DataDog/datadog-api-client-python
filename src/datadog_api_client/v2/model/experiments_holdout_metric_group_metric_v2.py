# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
    unset,
    UnsetType,
    UUID,
)


class ExperimentsHoldoutMetricGroupMetricV2(ModelNormal):
    validations = {
        "guardrail_cutoff": {
            "inclusive_maximum": 1,
            "inclusive_minimum": 0,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "guardrail_cutoff": (float, none_type),
            "metric_id": (UUID,),
        }

    attribute_map = {
        "guardrail_cutoff": "guardrail_cutoff",
        "metric_id": "metric_id",
    }

    def __init__(self_, metric_id: UUID, guardrail_cutoff: Union[float, none_type, UnsetType] = unset, **kwargs):
        """
        Metric binding within an additional holdout metric group.

        :param guardrail_cutoff: Optional guardrail cutoff threshold between 0 and 1.
        :type guardrail_cutoff: float, none_type, optional

        :param metric_id: UUID of the metric.
        :type metric_id: UUID
        """
        if guardrail_cutoff is not unset:
            kwargs["guardrail_cutoff"] = guardrail_cutoff
        super().__init__(kwargs)

        self_.metric_id = metric_id
