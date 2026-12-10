# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class GpuBenchmarkDatasetVolume(ModelNormal):
    validations = {
        "claim_name": {
            "max_length": 253,
        },
        "path": {
            "max_length": 1024,
            "min_length": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "claim_name": (str,),
            "path": (str,),
        }

    attribute_map = {
        "claim_name": "claim_name",
        "path": "path",
    }

    def __init__(self_, claim_name: str, path: str, **kwargs):
        """
        Where a dataset is in its cluster: a file (Mooncake traces) or a directory of
        per-trace JSON files (Weka traces) on a PersistentVolumeClaim of the cluster's
        benchmark namespace, ``datadog-gpu-benchmark``. Runs mount it read-only; Datadog never
        reads it, so its records are only checked when a run loads them. Required for a
        dataset in a cluster, and not allowed otherwise.

        :param claim_name: The name of the PersistentVolumeClaim, a DNS-1123 subdomain. The ``datadog-gpu-benchmark`` Helm chart creates ``datadog-gpu-benchmark-datasets`` with ``datasetVolume.enabled``.
        :type claim_name: str

        :param path: The path of the dataset, relative to the volume's root, already clean and without ``..`` segments.
        :type path: str
        """
        super().__init__(kwargs)

        self_.claim_name = claim_name
        self_.path = path
