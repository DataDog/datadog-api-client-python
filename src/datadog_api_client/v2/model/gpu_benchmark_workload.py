# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.gpu_benchmark_workload_dataset import GpuBenchmarkWorkloadDataset
    from datadog_api_client.v2.model.gpu_benchmark_distribution import GpuBenchmarkDistribution
    from datadog_api_client.v2.model.gpu_benchmark_scenario import GpuBenchmarkScenario


class GpuBenchmarkWorkload(ModelNormal):
    validations = {
        "concurrency": {
            "inclusive_maximum": 1024,
            "inclusive_minimum": 1,
        },
        "dataset_entries": {
            "inclusive_maximum": 10000,
            "inclusive_minimum": 1,
        },
        "random_seed": {
            "inclusive_maximum": 2147483647,
            "inclusive_minimum": 0,
        },
        "request_count": {
            "inclusive_maximum": 10000,
            "inclusive_minimum": 1,
        },
        "warmup_concurrency": {
            "inclusive_maximum": 1024,
            "inclusive_minimum": 1,
        },
        "warmup_request_count": {
            "inclusive_maximum": 1000,
            "inclusive_minimum": 0,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_workload_dataset import GpuBenchmarkWorkloadDataset
        from datadog_api_client.v2.model.gpu_benchmark_distribution import GpuBenchmarkDistribution
        from datadog_api_client.v2.model.gpu_benchmark_scenario import GpuBenchmarkScenario

        return {
            "concurrency": (int,),
            "dataset": (GpuBenchmarkWorkloadDataset,),
            "dataset_entries": (int,),
            "force_min_tokens": (bool,),
            "input_tokens": (GpuBenchmarkDistribution,),
            "output_tokens": (GpuBenchmarkDistribution,),
            "random_seed": (int,),
            "request_count": (int,),
            "scenario": (GpuBenchmarkScenario,),
            "turns": (GpuBenchmarkDistribution,),
            "warmup_concurrency": (int,),
            "warmup_request_count": (int,),
        }

    attribute_map = {
        "concurrency": "concurrency",
        "dataset": "dataset",
        "dataset_entries": "dataset_entries",
        "force_min_tokens": "force_min_tokens",
        "input_tokens": "input_tokens",
        "output_tokens": "output_tokens",
        "random_seed": "random_seed",
        "request_count": "request_count",
        "scenario": "scenario",
        "turns": "turns",
        "warmup_concurrency": "warmup_concurrency",
        "warmup_request_count": "warmup_request_count",
    }

    def __init__(
        self_,
        concurrency: int,
        input_tokens: GpuBenchmarkDistribution,
        output_tokens: GpuBenchmarkDistribution,
        request_count: int,
        warmup_request_count: int,
        dataset: Union[GpuBenchmarkWorkloadDataset, UnsetType] = unset,
        dataset_entries: Union[int, UnsetType] = unset,
        force_min_tokens: Union[bool, UnsetType] = unset,
        random_seed: Union[int, UnsetType] = unset,
        scenario: Union[GpuBenchmarkScenario, UnsetType] = unset,
        turns: Union[GpuBenchmarkDistribution, UnsetType] = unset,
        warmup_concurrency: Union[int, UnsetType] = unset,
        **kwargs,
    ):
        """
        The traffic of a run: synthetic prompts, a scenario, or the organization's own dataset. Part of the run definition. On update, it replaces the stored workload as a whole.

        :param concurrency: Number of requests in flight at once: 1 to 1024, or with a scenario, the number of sessions replayed at once, 1 to 128.
        :type concurrency: int

        :param dataset: A dataset of the organization, replayed instead of synthetic prompts: ``input_tokens`` ,
            ``output_tokens`` , ``turns`` and ``dataset_entries`` keep their values but are ignored. Not
            allowed with a scenario. The dataset must be ready, and where the benchmark runs: an
            uploaded dataset for runs from Datadog, a dataset in the same cluster for runs in a
            cluster.
        :type dataset: GpuBenchmarkWorkloadDataset, optional

        :param dataset_entries: Number of synthetic conversations generated and cycled through.
        :type dataset_entries: int, optional

        :param force_min_tokens: Pins each replayed request's ``min_tokens`` to its recorded output length, so that a server that ends responses early, for example after a tool call despite ``ignore_eos`` , still generates the recorded tokens. Only with ``scenario`` or ``dataset``.
        :type force_min_tokens: bool, optional

        :param input_tokens: A normal distribution of a count, such as tokens or turns.
        :type input_tokens: GpuBenchmarkDistribution

        :param output_tokens: A normal distribution of a count, such as tokens or turns.
        :type output_tokens: GpuBenchmarkDistribution

        :param random_seed: Seed of prompt generation, so that runs send the same prompts. Unset leaves runs unseeded, except a scenario's, which default to 42.
        :type random_seed: int, optional

        :param request_count: Number of requests measured. Every turn of a conversation counts.
        :type request_count: int

        :param scenario: A named AIPerf scenario, which fixes everything but the load.
        :type scenario: GpuBenchmarkScenario, optional

        :param turns: A normal distribution of a count, such as tokens or turns.
        :type turns: GpuBenchmarkDistribution, optional

        :param warmup_concurrency: Concurrency of the warm-up phase. Defaults to ``concurrency``.
        :type warmup_concurrency: int, optional

        :param warmup_request_count: Number of requests sent before measuring.
        :type warmup_request_count: int
        """
        if dataset is not unset:
            kwargs["dataset"] = dataset
        if dataset_entries is not unset:
            kwargs["dataset_entries"] = dataset_entries
        if force_min_tokens is not unset:
            kwargs["force_min_tokens"] = force_min_tokens
        if random_seed is not unset:
            kwargs["random_seed"] = random_seed
        if scenario is not unset:
            kwargs["scenario"] = scenario
        if turns is not unset:
            kwargs["turns"] = turns
        if warmup_concurrency is not unset:
            kwargs["warmup_concurrency"] = warmup_concurrency
        super().__init__(kwargs)

        self_.concurrency = concurrency
        self_.input_tokens = input_tokens
        self_.output_tokens = output_tokens
        self_.request_count = request_count
        self_.warmup_request_count = warmup_request_count
