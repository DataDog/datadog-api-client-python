# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class GpuBenchmarkConfigSettingSource(ModelSimple):
    """
    Where a setting was read: the deployment's manifest, its metrics, or its endpoint; or, for a configuration the client declared, `declared` or `baseten_api` (read from the Baseten API).

    :param value: Must be one of ["manifest", "metrics", "endpoint", "declared", "baseten_api"].
    :type value: str
    """

    allowed_values = {
        "manifest",
        "metrics",
        "endpoint",
        "declared",
        "baseten_api",
    }
    MANIFEST: ClassVar["GpuBenchmarkConfigSettingSource"]
    METRICS: ClassVar["GpuBenchmarkConfigSettingSource"]
    ENDPOINT: ClassVar["GpuBenchmarkConfigSettingSource"]
    DECLARED: ClassVar["GpuBenchmarkConfigSettingSource"]
    BASETEN_API: ClassVar["GpuBenchmarkConfigSettingSource"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


GpuBenchmarkConfigSettingSource.MANIFEST = GpuBenchmarkConfigSettingSource("manifest")
GpuBenchmarkConfigSettingSource.METRICS = GpuBenchmarkConfigSettingSource("metrics")
GpuBenchmarkConfigSettingSource.ENDPOINT = GpuBenchmarkConfigSettingSource("endpoint")
GpuBenchmarkConfigSettingSource.DECLARED = GpuBenchmarkConfigSettingSource("declared")
GpuBenchmarkConfigSettingSource.BASETEN_API = GpuBenchmarkConfigSettingSource("baseten_api")
