# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelComposed,
    cached_property,
)


class DatadogCredentialsUpdate(ModelComposed):
    def __init__(self, **kwargs):
        """
        The definition of the ``DatadogCredentialsUpdate`` object.

        :param api_key: The `DatadogAPIKeyUpdate` `api_key`.
        :type api_key: DatadogAPIKeyUpdateApiKey, optional

        :param app_key: The `DatadogAPIKeyUpdate` `app_key`.
        :type app_key: DatadogAPIKeyUpdateAppKey, optional

        :param datacenter: The `DatadogAPIKeyUpdate` `datacenter`.
        :type datacenter: DatadogAPIKeyUpdateDatacenter, optional

        :param subdomain: Custom subdomain used for Datadog URLs generated with this Connection. For example, if this org uses `https://acme.datadoghq.com` to access Datadog, set this field to `acme`. If this field is omitted, generated URLs will use the default site URL for its datacenter (see [https://docs.datadoghq.com/getting_started/site](https://docs.datadoghq.com/getting_started/site)).
        :type subdomain: DatadogAPIKeySubdomain, optional

        :param type: The definition of the `DatadogAPIKey` object.
        :type type: DatadogAPIKeyType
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
        from datadog_api_client_actions.v2.model.datadog_api_key_update import DatadogAPIKeyUpdate

        return {
            "oneOf": [
                DatadogAPIKeyUpdate,
            ],
        }
