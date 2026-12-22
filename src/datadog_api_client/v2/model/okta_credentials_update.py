# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class OktaCredentialsUpdate(ModelComposed):
    def __init__(self, **kwargs):
        """
        The definition of the ``OktaCredentialsUpdate`` object.

        :param api_token: Your [Okta API token](https://developer.okta.com/docs/guides/create-an-api-token/main/). Note: don't provide the `SSWS ` prefix.
        :type api_token: OktaAPITokenUpdateApiToken, optional

        :param domain: [Locate the domain](https://developer.okta.com/docs/guides/find-your-domain/main/) associated with your Okta organization (e.g., `example.okta.com`)
        :type domain: OktaAPITokenUpdateDomain, optional

        :param type: The definition of the `OktaAPIToken` object.
        :type type: OktaAPITokenType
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
        from datadog_api_client.v2.model.okta_api_token_update import OktaAPITokenUpdate

        return {
            "oneOf": [
                OktaAPITokenUpdate,
            ],
        }
