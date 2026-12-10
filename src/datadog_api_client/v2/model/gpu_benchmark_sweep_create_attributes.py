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
    from datadog_api_client.v2.model.gpu_benchmark_sweep_kind import GpuBenchmarkSweepKind


class GpuBenchmarkSweepCreateAttributes(ModelNormal):
    validations = {
        "concurrency_levels": {
            "max_items": 16,
        },
        "goodput_threshold": {
            "inclusive_maximum": 1,
        },
        "max_concurrency": {
            "inclusive_maximum": 1024,
            "inclusive_minimum": 1,
        },
        "min_concurrency": {
            "inclusive_maximum": 1024,
            "inclusive_minimum": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_sweep_kind import GpuBenchmarkSweepKind

        return {
            "concurrency_levels": ([int],),
            "goodput_threshold": (float,),
            "kind": (GpuBenchmarkSweepKind,),
            "max_concurrency": (int,),
            "min_concurrency": (int,),
        }

    attribute_map = {
        "concurrency_levels": "concurrency_levels",
        "goodput_threshold": "goodput_threshold",
        "kind": "kind",
        "max_concurrency": "max_concurrency",
        "min_concurrency": "min_concurrency",
    }

    def __init__(
        self_,
        kind: GpuBenchmarkSweepKind,
        concurrency_levels: Union[List[int], UnsetType] = unset,
        goodput_threshold: Union[float, UnsetType] = unset,
        max_concurrency: Union[int, UnsetType] = unset,
        min_concurrency: Union[int, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of a sweep to start. A search takes a range, a curve its levels.

        :param concurrency_levels: Concurrency levels, ascending and without repeats.
        :type concurrency_levels: [int], optional

        :param goodput_threshold: Share of requests within the targets a step needs to pass: greater than 0 and at most 1.
        :type goodput_threshold: float, optional

        :param kind: Kind of sweep. ``search`` finds the highest concurrency whose share of requests within the targets reaches ``goodput_threshold`` , and needs targets; ``curve`` runs every concurrency in ``concurrency_levels``.
        :type kind: GpuBenchmarkSweepKind

        :param max_concurrency: Highest concurrency of a search, at least ``min_concurrency``.
        :type max_concurrency: int, optional

        :param min_concurrency: Lowest concurrency of a search.
        :type min_concurrency: int, optional
        """
        if concurrency_levels is not unset:
            kwargs["concurrency_levels"] = concurrency_levels
        if goodput_threshold is not unset:
            kwargs["goodput_threshold"] = goodput_threshold
        if max_concurrency is not unset:
            kwargs["max_concurrency"] = max_concurrency
        if min_concurrency is not unset:
            kwargs["min_concurrency"] = min_concurrency
        super().__init__(kwargs)

        self_.kind = kind
