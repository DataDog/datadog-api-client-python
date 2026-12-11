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
    pass


class CostRecommendationTag(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return ([str],)

    def __init__(self_, **kwargs):
        """
        The tags selected by the request's bare ``projection`` paths, by tag key: ``tag.env`` holds the values
        of the tag ``env``. Present only when the request has ``projection`` and a tag matched.
        """
        super().__init__(kwargs)
