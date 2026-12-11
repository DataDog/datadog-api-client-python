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
    from datadog_api_client_code_security.v2.model.get_multiple_rulesets_request_data_attributes import (
        GetMultipleRulesetsRequestDataAttributes,
    )
    from datadog_api_client_code_security.v2.model.get_multiple_rulesets_request_data_type import (
        GetMultipleRulesetsRequestDataType,
    )


class GetMultipleRulesetsRequestData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_code_security.v2.model.get_multiple_rulesets_request_data_attributes import (
            GetMultipleRulesetsRequestDataAttributes,
        )
        from datadog_api_client_code_security.v2.model.get_multiple_rulesets_request_data_type import (
            GetMultipleRulesetsRequestDataType,
        )

        return {
            "attributes": (GetMultipleRulesetsRequestDataAttributes,),
            "id": (str,),
            "type": (GetMultipleRulesetsRequestDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        type: GetMultipleRulesetsRequestDataType,
        attributes: Union[GetMultipleRulesetsRequestDataAttributes, UnsetType] = unset,
        id: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The primary data object in the get-multiple-rulesets request, containing request attributes and resource type.

        :param attributes: The request attributes for fetching multiple rulesets, specifying which rulesets to retrieve and what data to include.
        :type attributes: GetMultipleRulesetsRequestDataAttributes, optional

        :param id: An optional identifier for the get-multiple-rulesets request resource.
        :type id: str, optional

        :param type: Get multiple rulesets request resource type.
        :type type: GetMultipleRulesetsRequestDataType
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        if id is not unset:
            kwargs["id"] = id
        super().__init__(kwargs)

        self_.type = type
