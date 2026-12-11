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
    from datadog_api_client_session_replay.v2.model.watcher_data_attributes import WatcherDataAttributes
    from datadog_api_client_session_replay.v2.model.watcher_data_type import WatcherDataType


class WatcherData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_session_replay.v2.model.watcher_data_attributes import WatcherDataAttributes
        from datadog_api_client_session_replay.v2.model.watcher_data_type import WatcherDataType

        return {
            "attributes": (WatcherDataAttributes,),
            "id": (str,),
            "type": (WatcherDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        type: WatcherDataType,
        attributes: Union[WatcherDataAttributes, UnsetType] = unset,
        id: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Data object representing a session watcher, including their identifier, type, and attributes.

        :param attributes: Attributes of a user who has watched a RUM replay session, including contact information and watch statistics.
        :type attributes: WatcherDataAttributes, optional

        :param id: Unique identifier of the watcher user.
        :type id: str, optional

        :param type: Rum replay watcher resource type.
        :type type: WatcherDataType
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        if id is not unset:
            kwargs["id"] = id
        super().__init__(kwargs)

        self_.type = type
