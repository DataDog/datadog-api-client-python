# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_ai_observability.v2.model.model_lab_facet_keys_data import ModelLabFacetKeysData


class ModelLabFacetKeysResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_ai_observability.v2.model.model_lab_facet_keys_data import ModelLabFacetKeysData

        return {
            "data": (ModelLabFacetKeysData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: ModelLabFacetKeysData, **kwargs):
        """
        Response containing available facet keys.

        :param data: A facet keys JSON:API resource object.
        :type data: ModelLabFacetKeysData
        """
        super().__init__(kwargs)

        self_.data = data
