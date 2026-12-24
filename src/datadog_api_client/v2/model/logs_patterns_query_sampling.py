# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class LogsPatternsQuerySampling(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "is_sampled": (bool,),
            "precision": (int,),
            "sampled_log_count": (int,),
            "sampling_rate": (float,),
        }

    attribute_map = {
        "is_sampled": "is_sampled",
        "precision": "precision",
        "sampled_log_count": "sampled_log_count",
        "sampling_rate": "sampling_rate",
    }

    def __init__(self_, is_sampled: bool, precision: int, sampled_log_count: int, sampling_rate: float, **kwargs):
        """
        How the sample used to compute the patterns relates to all matching logs. Only returned
        when ``options.scaled`` is ``true``.

        :param is_sampled: Whether the patterns were computed on a sample rather than on all matching logs.
        :type is_sampled: bool

        :param precision: Granularity that estimated counts are rounded to. ``1`` when counts are exact.
        :type precision: int

        :param sampled_log_count: Number of logs sampled to compute the patterns.
        :type sampled_log_count: int

        :param sampling_rate: Share of the matching logs that were sampled, between 0 and 1.
        :type sampling_rate: float
        """
        super().__init__(kwargs)

        self_.is_sampled = is_sampled
        self_.precision = precision
        self_.sampled_log_count = sampled_log_count
        self_.sampling_rate = sampling_rate
