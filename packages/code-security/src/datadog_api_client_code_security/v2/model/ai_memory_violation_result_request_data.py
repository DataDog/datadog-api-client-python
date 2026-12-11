# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_code_security.v2.model.ai_memory_violation_result_request_attributes import (
        AiMemoryViolationResultRequestAttributes,
    )
    from datadog_api_client_code_security.v2.model.ai_memory_violation_result_data_type import (
        AiMemoryViolationResultDataType,
    )


class AiMemoryViolationResultRequestData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_code_security.v2.model.ai_memory_violation_result_request_attributes import (
            AiMemoryViolationResultRequestAttributes,
        )
        from datadog_api_client_code_security.v2.model.ai_memory_violation_result_data_type import (
            AiMemoryViolationResultDataType,
        )

        return {
            "attributes": (AiMemoryViolationResultRequestAttributes,),
            "id": (str,),
            "type": (AiMemoryViolationResultDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: Union[AiMemoryViolationResultRequestAttributes, UnsetType] = unset,
        id: Union[str, UnsetType] = unset,
        type: Union[AiMemoryViolationResultDataType, UnsetType] = unset,
        **kwargs,
    ):
        """
        Request data for creating an AI memory violation result.

        :param attributes: Attributes for creating an AI memory violation result.
        :type attributes: AiMemoryViolationResultRequestAttributes, optional

        :param id: The violation result identifier.
        :type id: str, optional

        :param type: AI memory violation result resource type.
        :type type: AiMemoryViolationResultDataType, optional
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        if id is not unset:
            kwargs["id"] = id
        if type is not unset:
            kwargs["type"] = type
        super().__init__(kwargs)
