# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_actions.v2.model.http_body import HTTPBody
    from datadog_api_client_actions.v2.model.http_header import HTTPHeader
    from datadog_api_client_actions.v2.model.http_token_response import HTTPTokenResponse
    from datadog_api_client_actions.v2.model.http_token import HTTPToken
    from datadog_api_client_actions.v2.model.http_token_auth_type import HTTPTokenAuthType
    from datadog_api_client_actions.v2.model.url_param import UrlParam


class HTTPTokenAuth(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_actions.v2.model.http_body import HTTPBody
        from datadog_api_client_actions.v2.model.http_header import HTTPHeader
        from datadog_api_client_actions.v2.model.http_token_response import HTTPTokenResponse
        from datadog_api_client_actions.v2.model.http_token import HTTPToken
        from datadog_api_client_actions.v2.model.http_token_auth_type import HTTPTokenAuthType
        from datadog_api_client_actions.v2.model.url_param import UrlParam

        return {
            "body": (HTTPBody,),
            "headers": ([HTTPHeader],),
            "http_tokens": ([HTTPTokenResponse],),
            "tokens": ([HTTPToken],),
            "type": (HTTPTokenAuthType,),
            "url_parameters": ([UrlParam],),
        }

    attribute_map = {
        "body": "body",
        "headers": "headers",
        "http_tokens": "http_tokens",
        "tokens": "tokens",
        "type": "type",
        "url_parameters": "url_parameters",
    }
    read_only_vars = {
        "http_tokens",
    }

    def __init__(
        self_,
        type: HTTPTokenAuthType,
        body: Union[HTTPBody, UnsetType] = unset,
        headers: Union[List[HTTPHeader], UnsetType] = unset,
        http_tokens: Union[List[HTTPTokenResponse], UnsetType] = unset,
        tokens: Union[List[HTTPToken], UnsetType] = unset,
        url_parameters: Union[List[UrlParam], UnsetType] = unset,
        **kwargs,
    ):
        """
        The definition of ``HTTPTokenAuth`` object.

        :param body: The definition of ``HTTPBody`` object.
        :type body: HTTPBody, optional

        :param headers: The ``HTTPTokenAuth`` ``headers``.
        :type headers: [HTTPHeader], optional

        :param http_tokens: HTTP authentication tokens returned by the API. Use ``tokens`` when creating or updating tokens.
        :type http_tokens: [HTTPTokenResponse], optional

        :param tokens: The ``HTTPTokenAuth`` ``tokens``.
        :type tokens: [HTTPToken], optional

        :param type: The definition of ``HTTPTokenAuthType`` object.
        :type type: HTTPTokenAuthType

        :param url_parameters: The ``HTTPTokenAuth`` ``url_parameters``.
        :type url_parameters: [UrlParam], optional
        """
        if body is not unset:
            kwargs["body"] = body
        if headers is not unset:
            kwargs["headers"] = headers
        if http_tokens is not unset:
            kwargs["http_tokens"] = http_tokens
        if tokens is not unset:
            kwargs["tokens"] = tokens
        if url_parameters is not unset:
            kwargs["url_parameters"] = url_parameters
        super().__init__(kwargs)

        self_.type = type
