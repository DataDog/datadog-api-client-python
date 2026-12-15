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
    from datadog_api_client_reference_tables.v2.model.batch_rows_query_response_data_relationships_rows import (
        BatchRowsQueryResponseDataRelationshipsRows,
    )


class BatchRowsQueryResponseDataRelationships(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_reference_tables.v2.model.batch_rows_query_response_data_relationships_rows import (
            BatchRowsQueryResponseDataRelationshipsRows,
        )

        return {
            "rows": (BatchRowsQueryResponseDataRelationshipsRows,),
        }

    attribute_map = {
        "rows": "rows",
    }

    def __init__(self_, rows: Union[BatchRowsQueryResponseDataRelationshipsRows, UnsetType] = unset, **kwargs):
        """
        Relationships of the batch rows query response data.

        :param rows: Relationship data containing the list of matching rows.
        :type rows: BatchRowsQueryResponseDataRelationshipsRows, optional
        """
        if rows is not unset:
            kwargs["rows"] = rows
        super().__init__(kwargs)
