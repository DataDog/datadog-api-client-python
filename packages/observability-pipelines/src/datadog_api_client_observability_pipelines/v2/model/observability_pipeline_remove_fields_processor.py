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
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_remove_fields_processor_type import (
        ObservabilityPipelineRemoveFieldsProcessorType,
    )


class ObservabilityPipelineRemoveFieldsProcessor(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_remove_fields_processor_type import (
            ObservabilityPipelineRemoveFieldsProcessorType,
        )

        return {
            "display_name": (str,),
            "enabled": (bool,),
            "fields": ([str],),
            "id": (str,),
            "include": (str,),
            "type": (ObservabilityPipelineRemoveFieldsProcessorType,),
        }

    attribute_map = {
        "display_name": "display_name",
        "enabled": "enabled",
        "fields": "fields",
        "id": "id",
        "include": "include",
        "type": "type",
    }

    def __init__(
        self_,
        enabled: bool,
        fields: List[str],
        id: str,
        include: str,
        type: ObservabilityPipelineRemoveFieldsProcessorType,
        display_name: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The ``remove_fields`` processor deletes specified fields from logs.

        **Supported pipeline types:** logs

        :param display_name: The display name for a component.
        :type display_name: str, optional

        :param enabled: Indicates whether the processor is enabled.
        :type enabled: bool

        :param fields: A list of field names to be removed from each log event.
        :type fields: [str]

        :param id: The unique identifier for this component. Used in other parts of the pipeline to reference this component (for example, as the ``input`` to downstream components).
        :type id: str

        :param include: A Datadog search query used to determine which logs this processor targets.
        :type include: str

        :param type: The processor type. The value should always be ``remove_fields``.
        :type type: ObservabilityPipelineRemoveFieldsProcessorType
        """
        if display_name is not unset:
            kwargs["display_name"] = display_name
        super().__init__(kwargs)

        self_.enabled = enabled
        self_.fields = fields
        self_.id = id
        self_.include = include
        self_.type = type
