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
    from datadog_api_client_dashboards.v2.model.secure_embed_viewing_preferences_theme import (
        SecureEmbedViewingPreferencesTheme,
    )


class SecureEmbedViewingPreferences(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_dashboards.v2.model.secure_embed_viewing_preferences_theme import (
            SecureEmbedViewingPreferencesTheme,
        )

        return {
            "high_density": (bool,),
            "theme": (SecureEmbedViewingPreferencesTheme,),
        }

    attribute_map = {
        "high_density": "high_density",
        "theme": "theme",
    }

    def __init__(
        self_,
        high_density: Union[bool, UnsetType] = unset,
        theme: Union[SecureEmbedViewingPreferencesTheme, UnsetType] = unset,
        **kwargs,
    ):
        """
        Display settings for the secure embed shared dashboard.

        :param high_density: Whether widgets are displayed in high density mode.
        :type high_density: bool, optional

        :param theme: The theme of the shared dashboard view. ``system`` follows the viewer's system default.
        :type theme: SecureEmbedViewingPreferencesTheme, optional
        """
        if high_density is not unset:
            kwargs["high_density"] = high_density
        if theme is not unset:
            kwargs["theme"] = theme
        super().__init__(kwargs)
