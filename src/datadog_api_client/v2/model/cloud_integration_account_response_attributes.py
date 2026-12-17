# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.cloud_integration_account_settings import CloudIntegrationAccountSettings


class CloudIntegrationAccountResponseAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.cloud_integration_account_settings import CloudIntegrationAccountSettings

        return {
            "created_at": (datetime,),
            "name": (str,),
            "settings": (CloudIntegrationAccountSettings,),
            "updated_at": (datetime,),
            "version": (int,),
        }

    attribute_map = {
        "created_at": "created_at",
        "name": "name",
        "settings": "settings",
        "updated_at": "updated_at",
        "version": "version",
    }
    read_only_vars = {
        "created_at",
        "updated_at",
        "version",
    }

    def __init__(
        self_,
        name: str,
        settings: CloudIntegrationAccountSettings,
        version: int,
        created_at: Union[datetime, UnsetType] = unset,
        updated_at: Union[datetime, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of a cloud integration account returned in responses. Secrets are never returned.

        :param created_at: Time the account was created.
        :type created_at: datetime, optional

        :param name: Human-readable name of the cloud integration account.
        :type name: str

        :param settings: Integration-specific settings of the account, validated against the integration's schema.
        :type settings: CloudIntegrationAccountSettings

        :param updated_at: Time the account was last updated.
        :type updated_at: datetime, optional

        :param version: Version of the account document, incremented on every write.
        :type version: int
        """
        if created_at is not unset:
            kwargs["created_at"] = created_at
        if updated_at is not unset:
            kwargs["updated_at"] = updated_at
        super().__init__(kwargs)

        self_.name = name
        self_.settings = settings
        self_.version = version
