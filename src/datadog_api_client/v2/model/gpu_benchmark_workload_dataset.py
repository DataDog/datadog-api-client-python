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
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.gpu_benchmark_dataset_replay import GpuBenchmarkDatasetReplay


class GpuBenchmarkWorkloadDataset(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_dataset_replay import GpuBenchmarkDatasetReplay

        return {
            "dataset_id": (UUID,),
            "name": (str,),
            "replay": (GpuBenchmarkDatasetReplay,),
        }

    attribute_map = {
        "dataset_id": "dataset_id",
        "name": "name",
        "replay": "replay",
    }
    read_only_vars = {
        "name",
    }

    def __init__(
        self_,
        dataset_id: UUID,
        name: Union[str, UnsetType] = unset,
        replay: Union[GpuBenchmarkDatasetReplay, UnsetType] = unset,
        **kwargs,
    ):
        """
        A dataset of the organization, replayed instead of synthetic prompts: ``input_tokens`` ,
        ``output_tokens`` , ``turns`` and ``dataset_entries`` keep their values but are ignored. Not
        allowed with a scenario. The dataset must be ready, and where the benchmark runs: an
        uploaded dataset for runs from Datadog, a dataset in the same cluster for runs in a
        cluster.

        :param dataset_id: The ID of the dataset.
        :type dataset_id: UUID

        :param name: The name of the dataset when the run started. Only returned on runs.
        :type name: str, optional

        :param replay: How a dataset is replayed: ``concurrency`` has ``concurrency`` users replay its sessions, honoring their recorded delays; ``timestamps`` sends each request at its recorded time, with ``concurrency`` as a cap and no warm-up, and needs a dataset whose records all have a timestamp.
        :type replay: GpuBenchmarkDatasetReplay, optional
        """
        if name is not unset:
            kwargs["name"] = name
        if replay is not unset:
            kwargs["replay"] = replay
        super().__init__(kwargs)

        self_.dataset_id = dataset_id
