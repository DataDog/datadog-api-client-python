# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class ApplicationSecurityWafExclusionFilterInput(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "address": (str,),
            "key_path": ([str],),
        }

    attribute_map = {
        "address": "address",
        "key_path": "key_path",
    }

    def __init__(self_, address: str, key_path: Union[List[str], UnsetType] = unset, **kwargs):
        """
        A request input, identified by its WAF address and an optional key path.

        :param address: The WAF address of the request input.
        :type address: str

        :param key_path: The path to a specific value inside the input.
        :type key_path: [str], optional
        """
        if key_path is not unset:
            kwargs["key_path"] = key_path
        super().__init__(kwargs)

        self_.address = address
