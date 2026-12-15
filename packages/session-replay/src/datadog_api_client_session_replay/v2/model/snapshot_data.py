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
    from datadog_api_client_session_replay.v2.model.snapshot_data_attributes import SnapshotDataAttributes
    from datadog_api_client_session_replay.v2.model.snapshot_update_request_data_type import (
        SnapshotUpdateRequestDataType,
    )


class SnapshotData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_session_replay.v2.model.snapshot_data_attributes import SnapshotDataAttributes
        from datadog_api_client_session_replay.v2.model.snapshot_update_request_data_type import (
            SnapshotUpdateRequestDataType,
        )

        return {
            "attributes": (SnapshotDataAttributes,),
            "id": (str,),
            "type": (SnapshotUpdateRequestDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }
    read_only_vars = {
        "id",
    }

    def __init__(
        self_,
        type: SnapshotUpdateRequestDataType,
        attributes: Union[SnapshotDataAttributes, UnsetType] = unset,
        id: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Data object representing a heatmap snapshot, including its identifier, type, and attributes.

        :param attributes: Attributes of a heatmap snapshot, including view context, device information, and audit metadata.
        :type attributes: SnapshotDataAttributes, optional

        :param id: Unique identifier of the heatmap snapshot.
        :type id: str, optional

        :param type: Snapshots resource type.
        :type type: SnapshotUpdateRequestDataType
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        if id is not unset:
            kwargs["id"] = id
        super().__init__(kwargs)

        self_.type = type
