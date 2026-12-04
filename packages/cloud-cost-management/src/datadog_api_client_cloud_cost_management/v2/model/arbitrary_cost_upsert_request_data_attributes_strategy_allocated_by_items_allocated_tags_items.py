# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


class ArbitraryCostUpsertRequestDataAttributesStrategyAllocatedByItemsAllocatedTagsItems(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "key": (str,),
            "value": (str,),
        }

    attribute_map = {
        "key": "key",
        "value": "value",
    }

    def __init__(self_, key: str, value: str, **kwargs):
        """
        The definition of ``ArbitraryCostUpsertRequestDataAttributesStrategyAllocatedByItemsAllocatedTagsItems`` object.

        :param key: The ``items`` ``key``.
        :type key: str

        :param value: The ``items`` ``value``.
        :type value: str
        """
        super().__init__(kwargs)

        self_.key = key
        self_.value = value
