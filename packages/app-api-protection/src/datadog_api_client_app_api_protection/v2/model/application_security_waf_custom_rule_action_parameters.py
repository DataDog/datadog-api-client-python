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


class ApplicationSecurityWafCustomRuleActionParameters(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "grpc_status_code": (int,),
            "location": (str,),
            "status_code": (int,),
            "type": (str,),
        }

    attribute_map = {
        "grpc_status_code": "grpc_status_code",
        "location": "location",
        "status_code": "status_code",
        "type": "type",
    }

    def __init__(
        self_,
        grpc_status_code: Union[int, UnsetType] = unset,
        location: Union[str, UnsetType] = unset,
        status_code: Union[int, UnsetType] = unset,
        type: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The parameters of the action. Required when the action is ``block_request`` or ``redirect_request``.

        :param grpc_status_code: The gRPC status code to return when the WAF custom rule blocks a gRPC request. Used only with ``block_request``.
        :type grpc_status_code: int, optional

        :param location: The location to redirect to when the WAF custom rule triggers. Used only with ``redirect_request`` ,
            where it is required. Must be a path starting with ``/`` or an ``http`` or ``https`` URL.
        :type location: str, optional

        :param status_code: The status code to return when the WAF custom rule triggers.
            With ``redirect_request`` , it must be 301, 302, 303, or 307.
        :type status_code: int, optional

        :param type: The type of the blocking response body. Used only with ``block_request``. Tracers support ``auto`` ,
            ``html`` , and ``json``.
        :type type: str, optional
        """
        if grpc_status_code is not unset:
            kwargs["grpc_status_code"] = grpc_status_code
        if location is not unset:
            kwargs["location"] = location
        if status_code is not unset:
            kwargs["status_code"] = status_code
        if type is not unset:
            kwargs["type"] = type
        super().__init__(kwargs)
