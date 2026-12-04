# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelComposed,
    cached_property,
)


class HTTPCredentials(ModelComposed):
    def __init__(self, **kwargs):
        """
        The definition of ``HTTPCredentials`` object.

        :param body: The definition of `HTTPBody` object.
        :type body: HTTPBody, optional

        :param headers: The `HTTPTokenAuth` `headers`.
        :type headers: [HTTPHeader], optional

        :param http_tokens: HTTP authentication tokens returned by the API. Use `tokens` when creating or updating tokens.
        :type http_tokens: [HTTPTokenResponse], optional

        :param tokens: The `HTTPTokenAuth` `tokens`.
        :type tokens: [HTTPToken], optional

        :param type: The definition of `HTTPTokenAuthType` object.
        :type type: HTTPTokenAuthType

        :param url_parameters: The `HTTPTokenAuth` `url_parameters`.
        :type url_parameters: [UrlParam], optional
        """
        super().__init__(kwargs)

    @cached_property
    def _composed_schemas(_):
        # we need this here to make our import statements work
        # we must store _composed_schemas in here so the code is only run
        # when we invoke this method. If we kept this at the class
        # level we would get an error because the class level
        # code would be run when this module is imported, and these composed
        # classes don't exist yet because their module has not finished
        # loading
        from datadog_api_client_actions.v2.model.http_token_auth import HTTPTokenAuth

        return {
            "oneOf": [
                HTTPTokenAuth,
            ],
        }
