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
    from datadog_api_client_code_security.v2.model.custom_ruleset_request_data import CustomRulesetRequestData


class CustomRulesetRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_code_security.v2.model.custom_ruleset_request_data import CustomRulesetRequestData

        return {
            "data": (CustomRulesetRequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[CustomRulesetRequestData, UnsetType] = unset, **kwargs):
        """
        Request body for creating or updating a custom ruleset.

        :param data: Data object for a custom ruleset create or update request. The resource ``id`` is
            required and must equal both ``attributes.name`` and, on update, the ``ruleset_name``
            path parameter; a request that omits it or supplies a different value is rejected
            with a 412 response.
        :type data: CustomRulesetRequestData, optional
        """
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
