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
    from datadog_api_client.v2.model.gpu_benchmark_cost_gpus import GpuBenchmarkCostGpus
    from datadog_api_client.v2.model.gpu_benchmark_cost_source import GpuBenchmarkCostSource


class GpuBenchmarkCost(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_cost_gpus import GpuBenchmarkCostGpus
        from datadog_api_client.v2.model.gpu_benchmark_cost_source import GpuBenchmarkCostSource

        return {
            "gpus": ([GpuBenchmarkCostGpus],),
            "source": (GpuBenchmarkCostSource,),
            "usd_per_hour": (float,),
            "usd_per_million_output_tokens": (float,),
            "usd_per_million_total_tokens": (float,),
        }

    attribute_map = {
        "gpus": "gpus",
        "source": "source",
        "usd_per_hour": "usd_per_hour",
        "usd_per_million_output_tokens": "usd_per_million_output_tokens",
        "usd_per_million_total_tokens": "usd_per_million_total_tokens",
    }

    def __init__(
        self_,
        gpus: List[GpuBenchmarkCostGpus],
        source: GpuBenchmarkCostSource,
        usd_per_hour: float,
        usd_per_million_output_tokens: Union[float, UnsetType] = unset,
        usd_per_million_total_tokens: Union[float, UnsetType] = unset,
        **kwargs,
    ):
        """
        Estimated cost of the GPUs serving the run, at the run's load: every GPU of the
        deployment as the run started (or else the benchmark's declared GPUs) counts for the
        whole time, and input tokens, CPU, networking, storage and idle time are left out. Set
        only when every GPU has a price: the benchmark's ``gpu.hour_price_usd`` , a Cloud Cost
        Management catalog price, or a list price. Computed when the run is read, so price updates
        apply to past runs.

        :param gpus: The priced GPUs, by role.
        :type gpus: [GpuBenchmarkCostGpus]

        :param source: Where the price comes from. ``benchmark`` is the benchmark's ``gpu.hour_price_usd`` ;
            ``cloud_cost_management`` is Cloud Cost Management's on-demand catalog price of each GPU's
            instance; ``list_price`` is an on-demand cloud list price for the GPU model, used for at
            least one GPU.
        :type source: GpuBenchmarkCostSource

        :param usd_per_hour: Price of all the deployment's GPUs for an hour, in US dollars.
        :type usd_per_hour: float

        :param usd_per_million_output_tokens: Cost of one million output tokens at the run's output throughput, in US dollars. Set once the run's results are recorded.
        :type usd_per_million_output_tokens: float, optional

        :param usd_per_million_total_tokens: Cost of one million input and output tokens at the run's total throughput, in US dollars. Set once the run's results are recorded.
        :type usd_per_million_total_tokens: float, optional
        """
        if usd_per_million_output_tokens is not unset:
            kwargs["usd_per_million_output_tokens"] = usd_per_million_output_tokens
        if usd_per_million_total_tokens is not unset:
            kwargs["usd_per_million_total_tokens"] = usd_per_million_total_tokens
        super().__init__(kwargs)

        self_.gpus = gpus
        self_.source = source
        self_.usd_per_hour = usd_per_hour
