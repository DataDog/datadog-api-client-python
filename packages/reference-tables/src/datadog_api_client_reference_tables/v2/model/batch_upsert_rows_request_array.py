# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_reference_tables.v2.model.batch_upsert_rows_request_data import BatchUpsertRowsRequestData


class BatchUpsertRowsRequestArray(ModelNormal):
    validations = {
        "data": {
            "max_items": 20971,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client_reference_tables.v2.model.batch_upsert_rows_request_data import (
            BatchUpsertRowsRequestData,
        )

        return {
            "data": ([BatchUpsertRowsRequestData],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: List[BatchUpsertRowsRequestData], **kwargs):
        """
        The request body for creating or updating multiple rows into a reference table.

        :param data: List of row resources to create or update in the reference table. The request payload can be up to 1 MiB.
        :type data: [BatchUpsertRowsRequestData]
        """
        super().__init__(kwargs)

        self_.data = data
