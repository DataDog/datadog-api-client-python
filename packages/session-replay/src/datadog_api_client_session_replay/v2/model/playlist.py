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
    from datadog_api_client_session_replay.v2.model.playlist_data import PlaylistData


class Playlist(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_session_replay.v2.model.playlist_data import PlaylistData

        return {
            "data": (PlaylistData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: PlaylistData, **kwargs):
        """
        A single RUM replay playlist resource returned by create, update, or get operations.

        :param data: Data object representing a RUM replay playlist, including its identifier, type, and attributes.
        :type data: PlaylistData
        """
        super().__init__(kwargs)

        self_.data = data
