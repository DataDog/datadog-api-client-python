# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
    unset,
    UnsetType,
)


class SyntheticsListTestsResponsePagination(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "next_number": (int, none_type),
        }

    attribute_map = {
        "next_number": "next_number",
    }

    def __init__(self_, next_number: Union[int, none_type, UnsetType] = unset, **kwargs):
        """
        Numbered pagination metadata.

        :param next_number: The next zero-based page number to request. An explicit ``null`` means there is no next numbered page.
            When this field is omitted, continuation is unknown. The next page may contain no readable tests.
        :type next_number: int, none_type, optional
        """
        if next_number is not unset:
            kwargs["next_number"] = next_number
        super().__init__(kwargs)
