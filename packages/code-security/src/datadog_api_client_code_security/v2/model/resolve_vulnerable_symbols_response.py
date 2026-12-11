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
    from datadog_api_client_code_security.v2.model.resolve_vulnerable_symbols_response_data import (
        ResolveVulnerableSymbolsResponseData,
    )


class ResolveVulnerableSymbolsResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_code_security.v2.model.resolve_vulnerable_symbols_response_data import (
            ResolveVulnerableSymbolsResponseData,
        )

        return {
            "data": (ResolveVulnerableSymbolsResponseData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[ResolveVulnerableSymbolsResponseData, UnsetType] = unset, **kwargs):
        """
        The top-level response object returned when resolving vulnerable symbols for a set of packages.

        :param data: The data object in a response for resolving vulnerable symbols, containing the result attributes and response type.
        :type data: ResolveVulnerableSymbolsResponseData, optional
        """
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
