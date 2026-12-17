# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.cloud_integration_account_secrets import CloudIntegrationAccountSecrets
    from datadog_api_client.v2.model.cloud_integration_account_settings import CloudIntegrationAccountSettings


class CloudIntegrationAccountCreateAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.cloud_integration_account_secrets import CloudIntegrationAccountSecrets
        from datadog_api_client.v2.model.cloud_integration_account_settings import CloudIntegrationAccountSettings

        return {
            "name": (str,),
            "secrets": (CloudIntegrationAccountSecrets,),
            "settings": (CloudIntegrationAccountSettings,),
        }

    attribute_map = {
        "name": "name",
        "secrets": "secrets",
        "settings": "settings",
    }

    def __init__(
        self_, name: str, secrets: CloudIntegrationAccountSecrets, settings: CloudIntegrationAccountSettings, **kwargs
    ):
        """
        Writable attributes used to create a cloud integration account.

        :param name: Human-readable name of the cloud integration account.
        :type name: str

        :param secrets: Secret values for the account, validated against the integration's schema and stored securely. Never returned in responses.
        :type secrets: CloudIntegrationAccountSecrets

        :param settings: Integration-specific settings of the account, validated against the integration's schema.
        :type settings: CloudIntegrationAccountSettings
        """
        super().__init__(kwargs)

        self_.name = name
        self_.secrets = secrets
        self_.settings = settings
