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
    from datadog_api_client_software_catalog.v2.model.update_outcomes_async_request_data import (
        UpdateOutcomesAsyncRequestData,
    )


class UpdateOutcomesAsyncRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_software_catalog.v2.model.update_outcomes_async_request_data import (
            UpdateOutcomesAsyncRequestData,
        )

        return {
            "data": (UpdateOutcomesAsyncRequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[UpdateOutcomesAsyncRequestData, UnsetType] = unset, **kwargs):
        """
        Scorecard outcomes batch request.

        :param data: Scorecard outcomes batch request data.
        :type data: UpdateOutcomesAsyncRequestData, optional
        """
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
