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
    from datadog_api_client_actions.v2.model.annotation_display_bounds import AnnotationDisplayBounds


class AnnotationDisplay(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_actions.v2.model.annotation_display_bounds import AnnotationDisplayBounds

        return {
            "bounds": (AnnotationDisplayBounds,),
        }

    attribute_map = {
        "bounds": "bounds",
    }

    def __init__(self_, bounds: Union[AnnotationDisplayBounds, UnsetType] = unset, **kwargs):
        """
        The annotation's position and size on the workflow canvas.

        :param bounds: Canvas coordinates and dimensions for an annotation on the workflow canvas.
        :type bounds: AnnotationDisplayBounds, optional
        """
        if bounds is not unset:
            kwargs["bounds"] = bounds
        super().__init__(kwargs)
