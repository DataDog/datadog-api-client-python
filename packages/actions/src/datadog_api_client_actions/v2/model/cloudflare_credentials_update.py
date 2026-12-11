# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelComposed,
    cached_property,
)


class CloudflareCredentialsUpdate(ModelComposed):
    def __init__(self, **kwargs):
        """
        The definition of the ``CloudflareCredentialsUpdate`` object.

        :param api_token: The `CloudflareAPITokenUpdate` `api_token`.
        :type api_token: CloudflareAPITokenUpdateApiToken, optional

        :param type: The definition of the `CloudflareAPIToken` object.
        :type type: CloudflareAPITokenType

        :param auth_email: The `CloudflareGlobalAPITokenUpdate` `auth_email`.
        :type auth_email: CloudflareGlobalAPITokenUpdateAuthEmail, optional

        :param global_api_key: The `CloudflareGlobalAPITokenUpdate` `global_api_key`.
        :type global_api_key: CloudflareGlobalAPITokenUpdateGlobalApiKey, optional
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
        from datadog_api_client_actions.v2.model.cloudflare_api_token_update import CloudflareAPITokenUpdate
        from datadog_api_client_actions.v2.model.cloudflare_global_api_token_update import (
            CloudflareGlobalAPITokenUpdate,
        )

        return {
            "oneOf": [
                CloudflareAPITokenUpdate,
                CloudflareGlobalAPITokenUpdate,
            ],
        }
