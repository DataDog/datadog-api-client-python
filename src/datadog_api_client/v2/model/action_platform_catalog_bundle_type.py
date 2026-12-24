# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ActionPlatformCatalogBundleType(ModelSimple):
    """
    Bundle resource type returned by the catalog API.

    :param value: If omitted defaults to "action_bundle". Must be one of ["action_bundle"].
    :type value: str
    """

    allowed_values = {
        "action_bundle",
    }
    ACTION_BUNDLE: ClassVar["ActionPlatformCatalogBundleType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ActionPlatformCatalogBundleType.ACTION_BUNDLE = ActionPlatformCatalogBundleType("action_bundle")
