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
    from datadog_api_client_session_replay.v2.model.playlist_data_attributes import PlaylistDataAttributes
    from datadog_api_client_session_replay.v2.model.playlist_data_type import PlaylistDataType


class PlaylistData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_session_replay.v2.model.playlist_data_attributes import PlaylistDataAttributes
        from datadog_api_client_session_replay.v2.model.playlist_data_type import PlaylistDataType

        return {
            "attributes": (PlaylistDataAttributes,),
            "id": (str,),
            "type": (PlaylistDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        type: PlaylistDataType,
        attributes: Union[PlaylistDataAttributes, UnsetType] = unset,
        id: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Data object representing a RUM replay playlist, including its identifier, type, and attributes.

        :param attributes: Attributes of a RUM replay playlist, including its name, description, session count, and audit timestamps.
        :type attributes: PlaylistDataAttributes, optional

        :param id: Unique identifier of the playlist.
        :type id: str, optional

        :param type: Rum replay playlist resource type.
        :type type: PlaylistDataType
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        if id is not unset:
            kwargs["id"] = id
        super().__init__(kwargs)

        self_.type = type
