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
    from datadog_api_client.v2.model.model_lab_run_update_data_request import ModelLabRunUpdateDataRequest


class ModelLabRunUpdateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.model_lab_run_update_data_request import ModelLabRunUpdateDataRequest

        return {
            "data": (ModelLabRunUpdateDataRequest,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: ModelLabRunUpdateDataRequest, **kwargs):
        """
        Request to update a Model Lab run.

        :param data: Data object for updating a Model Lab run.
        :type data: ModelLabRunUpdateDataRequest
        """
        super().__init__(kwargs)

        self_.data = data
