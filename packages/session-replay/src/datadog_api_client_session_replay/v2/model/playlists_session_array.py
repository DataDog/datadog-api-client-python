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
    from datadog_api_client_session_replay.v2.model.playlists_session_data import PlaylistsSessionData


class PlaylistsSessionArray(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_session_replay.v2.model.playlists_session_data import PlaylistsSessionData

        return {
            "data": ([PlaylistsSessionData],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: List[PlaylistsSessionData], **kwargs):
        """
        A list of RUM replay sessions belonging to a playlist.

        :param data: Array of playlist session data objects.
        :type data: [PlaylistsSessionData]
        """
        super().__init__(kwargs)

        self_.data = data
