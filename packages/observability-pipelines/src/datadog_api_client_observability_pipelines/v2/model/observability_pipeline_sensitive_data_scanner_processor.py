# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_sensitive_data_scanner_processor_rule import (
        ObservabilityPipelineSensitiveDataScannerProcessorRule,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_sensitive_data_scanner_processor_type import (
        ObservabilityPipelineSensitiveDataScannerProcessorType,
    )


class ObservabilityPipelineSensitiveDataScannerProcessor(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_sensitive_data_scanner_processor_rule import (
            ObservabilityPipelineSensitiveDataScannerProcessorRule,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_sensitive_data_scanner_processor_type import (
            ObservabilityPipelineSensitiveDataScannerProcessorType,
        )

        return {
            "display_name": (str,),
            "enabled": (bool,),
            "id": (str,),
            "include": (str,),
            "rules": ([ObservabilityPipelineSensitiveDataScannerProcessorRule],),
            "type": (ObservabilityPipelineSensitiveDataScannerProcessorType,),
        }

    attribute_map = {
        "display_name": "display_name",
        "enabled": "enabled",
        "id": "id",
        "include": "include",
        "rules": "rules",
        "type": "type",
    }

    def __init__(
        self_,
        enabled: bool,
        id: str,
        include: str,
        rules: List[ObservabilityPipelineSensitiveDataScannerProcessorRule],
        type: ObservabilityPipelineSensitiveDataScannerProcessorType,
        display_name: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The ``sensitive_data_scanner`` processor detects and optionally redacts sensitive data in log or trace events.

        **Supported pipeline types:** logs, traces

        :param display_name: The display name for a component.
        :type display_name: str, optional

        :param enabled: Indicates whether the processor is enabled.
        :type enabled: bool

        :param id: The unique identifier for this component. Used in other parts of the pipeline to reference this component (for example, as the ``input`` to downstream components).
        :type id: str

        :param include: A Datadog search query used to determine which events this processor targets.
        :type include: str

        :param rules: A list of rules for identifying and acting on sensitive data patterns.
        :type rules: [ObservabilityPipelineSensitiveDataScannerProcessorRule]

        :param type: The processor type. The value should always be ``sensitive_data_scanner``.
        :type type: ObservabilityPipelineSensitiveDataScannerProcessorType
        """
        if display_name is not unset:
            kwargs["display_name"] = display_name
        super().__init__(kwargs)

        self_.enabled = enabled
        self_.id = id
        self_.include = include
        self_.rules = rules
        self_.type = type
