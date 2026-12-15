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
    from datadog_api_client_session_replay.v2.model.snapshot_create_request_data import SnapshotCreateRequestData


class SnapshotCreateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_session_replay.v2.model.snapshot_create_request_data import SnapshotCreateRequestData

        return {
            "data": (SnapshotCreateRequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: SnapshotCreateRequestData, **kwargs):
        """
        Request body for creating a heatmap snapshot.

        :param data: Data object for a heatmap snapshot creation request, containing the resource type and attributes.
        :type data: SnapshotCreateRequestData
        """
        super().__init__(kwargs)

        self_.data = data
