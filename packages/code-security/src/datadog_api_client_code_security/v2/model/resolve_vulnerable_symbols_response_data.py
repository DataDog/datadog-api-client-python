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
    from datadog_api_client_code_security.v2.model.resolve_vulnerable_symbols_response_data_attributes import (
        ResolveVulnerableSymbolsResponseDataAttributes,
    )
    from datadog_api_client_code_security.v2.model.resolve_vulnerable_symbols_response_data_type import (
        ResolveVulnerableSymbolsResponseDataType,
    )


class ResolveVulnerableSymbolsResponseData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_code_security.v2.model.resolve_vulnerable_symbols_response_data_attributes import (
            ResolveVulnerableSymbolsResponseDataAttributes,
        )
        from datadog_api_client_code_security.v2.model.resolve_vulnerable_symbols_response_data_type import (
            ResolveVulnerableSymbolsResponseDataType,
        )

        return {
            "attributes": (ResolveVulnerableSymbolsResponseDataAttributes,),
            "id": (str,),
            "type": (ResolveVulnerableSymbolsResponseDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        type: ResolveVulnerableSymbolsResponseDataType,
        attributes: Union[ResolveVulnerableSymbolsResponseDataAttributes, UnsetType] = unset,
        id: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The data object in a response for resolving vulnerable symbols, containing the result attributes and response type.

        :param attributes: The attributes of a response containing resolved vulnerable symbols, organized by package.
        :type attributes: ResolveVulnerableSymbolsResponseDataAttributes, optional

        :param id: The unique identifier for this response data object.
        :type id: str, optional

        :param type: The type identifier for responses containing resolved vulnerable symbols.
        :type type: ResolveVulnerableSymbolsResponseDataType
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        if id is not unset:
            kwargs["id"] = id
        super().__init__(kwargs)

        self_.type = type
