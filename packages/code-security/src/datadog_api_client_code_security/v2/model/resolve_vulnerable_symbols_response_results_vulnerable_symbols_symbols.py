# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class ResolveVulnerableSymbolsResponseResultsVulnerableSymbolsSymbols(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "name": (str,),
            "type": (str,),
            "value": (str,),
        }

    attribute_map = {
        "name": "name",
        "type": "type",
        "value": "value",
    }

    def __init__(
        self_,
        name: Union[str, UnsetType] = unset,
        type: Union[str, UnsetType] = unset,
        value: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        A symbol identified as vulnerable within a dependency, including its name, type, and value.

        :param name: The name of the vulnerable symbol.
        :type name: str, optional

        :param type: The type classification of the vulnerable symbol (e.g., function, class, variable).
        :type type: str, optional

        :param value: The value or identifier associated with the vulnerable symbol.
        :type value: str, optional
        """
        if name is not unset:
            kwargs["name"] = name
        if type is not unset:
            kwargs["type"] = type
        if value is not unset:
            kwargs["value"] = value
        super().__init__(kwargs)
