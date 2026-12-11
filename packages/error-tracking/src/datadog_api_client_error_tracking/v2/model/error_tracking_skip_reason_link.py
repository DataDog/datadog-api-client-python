# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


class ErrorTrackingSkipReasonLink(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "href": (str,),
            "label": (str,),
        }

    attribute_map = {
        "href": "href",
        "label": "label",
    }

    def __init__(self_, href: str, label: str, **kwargs):
        """
        Link to a settings page or documentation for a skip reason.

        :param href: Link destination URL.
        :type href: str

        :param label: Display text for the link.
        :type label: str
        """
        super().__init__(kwargs)

        self_.href = href
        self_.label = label
