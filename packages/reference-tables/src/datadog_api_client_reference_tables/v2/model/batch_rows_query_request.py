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
    from datadog_api_client_reference_tables.v2.model.batch_rows_query_request_data import BatchRowsQueryRequestData


class BatchRowsQueryRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_reference_tables.v2.model.batch_rows_query_request_data import BatchRowsQueryRequestData

        return {
            "data": (BatchRowsQueryRequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[BatchRowsQueryRequestData, UnsetType] = unset, **kwargs):
        """
        Request object for querying multiple rows from a reference table by their identifiers.

        :param data: Data object for a batch rows query request.
        :type data: BatchRowsQueryRequestData, optional
        """
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
