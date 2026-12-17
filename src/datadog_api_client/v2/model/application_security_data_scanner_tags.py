# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class ApplicationSecurityDataScannerTags(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return (str,)

    @cached_property
    def openapi_types(_):
        return {
            "category": (str,),
            "type": (str,),
        }

    attribute_map = {
        "category": "category",
        "type": "type",
    }

    def __init__(self_, category: str, type: str, **kwargs):
        """
        The tags of the API data scanner. ``category`` and ``type`` are required; other tags are kept as given.

        :param category: The category of the data detected by the scanner.
        :type category: str

        :param type: The type of the data detected by the scanner.
        :type type: str
        """
        super().__init__(kwargs)

        self_.category = category
        self_.type = type
