# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.gpu_benchmark_config_setting_source import GpuBenchmarkConfigSettingSource


class GpuBenchmarkConfigSetting(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_config_setting_source import GpuBenchmarkConfigSettingSource

        return {
            "name": (str,),
            "source": (GpuBenchmarkConfigSettingSource,),
            "value": (str,),
        }

    attribute_map = {
        "name": "name",
        "source": "source",
        "value": "value",
    }

    def __init__(self_, name: str, source: GpuBenchmarkConfigSettingSource, value: str, **kwargs):
        """
        One of the engine's other settings: an argument, an engine environment variable (named ``env.<NAME>`` ), or a value the engine reported.

        :param name: Name of the setting.
        :type name: str

        :param source: Where a setting was read: the deployment's manifest, its metrics, or its endpoint; or, for a configuration the client declared, ``declared`` or ``baseten_api`` (read from the Baseten API).
        :type source: GpuBenchmarkConfigSettingSource

        :param value: Value of the setting.
        :type value: str
        """
        super().__init__(kwargs)

        self_.name = name
        self_.source = source
        self_.value = value
