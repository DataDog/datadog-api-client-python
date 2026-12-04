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
    from datadog_api_client_rum.v2.model.rum_recovery_batch_list_data import RumRecoveryBatchListData
    from datadog_api_client_rum.v2.model.rum_recovery_batch_list_meta import RumRecoveryBatchListMeta


class RumRecoveryBatchListResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_rum.v2.model.rum_recovery_batch_list_data import RumRecoveryBatchListData
        from datadog_api_client_rum.v2.model.rum_recovery_batch_list_meta import RumRecoveryBatchListMeta

        return {
            "data": ([RumRecoveryBatchListData],),
            "meta": (RumRecoveryBatchListMeta,),
        }

    attribute_map = {
        "data": "data",
        "meta": "meta",
    }

    def __init__(self_, data: List[RumRecoveryBatchListData], meta: RumRecoveryBatchListMeta, **kwargs):
        """
        JSON:API document.

        :param data: Batch requests ordered newest first. A filtered page can be empty while meta.next_cursor is present.
        :type data: [RumRecoveryBatchListData]

        :param meta: Batch-list pagination metadata.
        :type meta: RumRecoveryBatchListMeta
        """
        super().__init__(kwargs)

        self_.data = data
        self_.meta = meta
