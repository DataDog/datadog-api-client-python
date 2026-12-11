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
    from datadog_api_client_session_replay.v2.model.watch_data_attributes import WatchDataAttributes
    from datadog_api_client_session_replay.v2.model.watch_data_type import WatchDataType


class WatchData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_session_replay.v2.model.watch_data_attributes import WatchDataAttributes
        from datadog_api_client_session_replay.v2.model.watch_data_type import WatchDataType

        return {
            "attributes": (WatchDataAttributes,),
            "id": (str,),
            "type": (WatchDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        type: WatchDataType,
        attributes: Union[WatchDataAttributes, UnsetType] = unset,
        id: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Data object representing a session watch record, including its identifier, type, and attributes.

        :param attributes: Attributes for recording a session watch event, including the application, event reference, and timestamp.
        :type attributes: WatchDataAttributes, optional

        :param id: Unique identifier of the watch record.
        :type id: str, optional

        :param type: Rum replay watch resource type.
        :type type: WatchDataType
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        if id is not unset:
            kwargs["id"] = id
        super().__init__(kwargs)

        self_.type = type
