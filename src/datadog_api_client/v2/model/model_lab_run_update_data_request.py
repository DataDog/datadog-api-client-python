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
    from datadog_api_client.v2.model.model_lab_run_update_data_attributes_request import (
        ModelLabRunUpdateDataAttributesRequest,
    )
    from datadog_api_client.v2.model.model_lab_run_type import ModelLabRunType


class ModelLabRunUpdateDataRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.model_lab_run_update_data_attributes_request import (
            ModelLabRunUpdateDataAttributesRequest,
        )
        from datadog_api_client.v2.model.model_lab_run_type import ModelLabRunType

        return {
            "attributes": (ModelLabRunUpdateDataAttributesRequest,),
            "id": (str,),
            "type": (ModelLabRunType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(self_, attributes: ModelLabRunUpdateDataAttributesRequest, id: str, type: ModelLabRunType, **kwargs):
        """
        Data object for updating a Model Lab run.

        :param attributes: Attributes for updating a Model Lab run.
        :type attributes: ModelLabRunUpdateDataAttributesRequest

        :param id: The ID of the run. It must match the ``run_id`` path parameter.
        :type id: str

        :param type: The JSON:API type for a Model Lab run resource.
        :type type: ModelLabRunType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
