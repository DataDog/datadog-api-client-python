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
    from datadog_api_client_synthetics.v2.model.deleted_test_response_data import DeletedTestResponseData


class DeletedTestsResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_synthetics.v2.model.deleted_test_response_data import DeletedTestResponseData

        return {
            "data": ([DeletedTestResponseData],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[List[DeletedTestResponseData], UnsetType] = unset, **kwargs):
        """
        Response containing the list of deleted Synthetic tests.

        :param data: List of deleted Synthetic test data objects.
        :type data: [DeletedTestResponseData], optional
        """
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
