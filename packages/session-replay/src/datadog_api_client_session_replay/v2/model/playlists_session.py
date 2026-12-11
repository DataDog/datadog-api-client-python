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
    from datadog_api_client_session_replay.v2.model.playlists_session_data import PlaylistsSessionData


class PlaylistsSession(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_session_replay.v2.model.playlists_session_data import PlaylistsSessionData

        return {
            "data": (PlaylistsSessionData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: PlaylistsSessionData, **kwargs):
        """
        A single RUM replay session resource as it appears within a playlist context.

        :param data: Data object representing a session within a playlist, including its identifier, type, and attributes.
        :type data: PlaylistsSessionData
        """
        super().__init__(kwargs)

        self_.data = data
