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
    from datadog_api_client_code_security.v2.model.resolve_vulnerable_symbols_request_data import (
        ResolveVulnerableSymbolsRequestData,
    )


class ResolveVulnerableSymbolsRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_code_security.v2.model.resolve_vulnerable_symbols_request_data import (
            ResolveVulnerableSymbolsRequestData,
        )

        return {
            "data": (ResolveVulnerableSymbolsRequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[ResolveVulnerableSymbolsRequestData, UnsetType] = unset, **kwargs):
        """
        The top-level request object for resolving vulnerable symbols in a set of packages.

        :param data: The data object in a request to resolve vulnerable symbols, containing the package PURLs and request type.
        :type data: ResolveVulnerableSymbolsRequestData, optional
        """
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
