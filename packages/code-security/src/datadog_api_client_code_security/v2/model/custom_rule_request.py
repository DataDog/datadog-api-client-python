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
    from datadog_api_client_code_security.v2.model.custom_rule_request_data import CustomRuleRequestData


class CustomRuleRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_code_security.v2.model.custom_rule_request_data import CustomRuleRequestData

        return {
            "_authentication_token": (str,),
            "data": (CustomRuleRequestData,),
        }

    attribute_map = {
        "_authentication_token": "_authentication_token",
        "data": "data",
    }

    def __init__(
        self_,
        _authentication_token: Union[str, UnsetType] = unset,
        data: Union[CustomRuleRequestData, UnsetType] = unset,
        **kwargs,
    ):
        """
        Request body for creating or updating a custom rule.

        :param _authentication_token: CSRF token for security, sent by browser-based clients. Ignored by the API when absent.
        :type _authentication_token: str, optional

        :param data: Data object for a custom rule create or update request.
        :type data: CustomRuleRequestData, optional
        """
        if _authentication_token is not unset:
            kwargs["_authentication_token"] = _authentication_token
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
