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
    from datadog_api_client_error_tracking.v2.model.error_tracking_skip_reason_link import ErrorTrackingSkipReasonLink


class ErrorTrackingSkipReasonExplanation(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_error_tracking.v2.model.error_tracking_skip_reason_link import (
            ErrorTrackingSkipReasonLink,
        )

        return {
            "link": (ErrorTrackingSkipReasonLink,),
            "meaning": (str,),
            "resolution": (str,),
        }

    attribute_map = {
        "link": "link",
        "meaning": "meaning",
        "resolution": "resolution",
    }

    def __init__(
        self_,
        meaning: str,
        link: Union[ErrorTrackingSkipReasonLink, UnsetType] = unset,
        resolution: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Source-specific explanation of a skip reason.

        :param link: Link to a settings page or documentation for a skip reason.
        :type link: ErrorTrackingSkipReasonLink, optional

        :param meaning: Explanation of why errors were skipped for this reason.
        :type meaning: str

        :param resolution: Steps to get these errors tracked, if a resolution is available.
        :type resolution: str, optional
        """
        if link is not unset:
            kwargs["link"] = link
        if resolution is not unset:
            kwargs["resolution"] = resolution
        super().__init__(kwargs)

        self_.meaning = meaning
