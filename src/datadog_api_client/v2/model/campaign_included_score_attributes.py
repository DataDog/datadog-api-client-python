# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class CampaignIncludedScoreAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "aggregation": (str,),
            "denominator": (int,),
            "numerator": (int,),
            "score": (float,),
            "total_fail": (int,),
            "total_no_data": (int,),
            "total_pass": (int,),
            "total_skip": (int,),
        }

    attribute_map = {
        "aggregation": "aggregation",
        "denominator": "denominator",
        "numerator": "numerator",
        "score": "score",
        "total_fail": "total_fail",
        "total_no_data": "total_no_data",
        "total_pass": "total_pass",
        "total_skip": "total_skip",
    }

    def __init__(
        self_,
        aggregation: Union[str, UnsetType] = unset,
        denominator: Union[int, UnsetType] = unset,
        numerator: Union[int, UnsetType] = unset,
        score: Union[float, UnsetType] = unset,
        total_fail: Union[int, UnsetType] = unset,
        total_no_data: Union[int, UnsetType] = unset,
        total_pass: Union[int, UnsetType] = unset,
        total_skip: Union[int, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of a campaign score.

        :param aggregation: What the score covers, ``campaign`` or ``campaign-rule``.
        :type aggregation: str, optional

        :param denominator: The denominator of the score.
        :type denominator: int, optional

        :param numerator: The numerator of the score.
        :type numerator: int, optional

        :param score: The score, as a percentage from 0 to 100.
        :type score: float, optional

        :param total_fail: The number of failing outcomes.
        :type total_fail: int, optional

        :param total_no_data: The number of outcomes with no data.
        :type total_no_data: int, optional

        :param total_pass: The number of passing outcomes.
        :type total_pass: int, optional

        :param total_skip: The number of skipped outcomes.
        :type total_skip: int, optional
        """
        if aggregation is not unset:
            kwargs["aggregation"] = aggregation
        if denominator is not unset:
            kwargs["denominator"] = denominator
        if numerator is not unset:
            kwargs["numerator"] = numerator
        if score is not unset:
            kwargs["score"] = score
        if total_fail is not unset:
            kwargs["total_fail"] = total_fail
        if total_no_data is not unset:
            kwargs["total_no_data"] = total_no_data
        if total_pass is not unset:
            kwargs["total_pass"] = total_pass
        if total_skip is not unset:
            kwargs["total_skip"] = total_skip
        super().__init__(kwargs)
