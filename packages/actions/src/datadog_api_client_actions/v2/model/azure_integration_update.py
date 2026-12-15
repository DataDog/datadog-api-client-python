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
    from datadog_api_client_actions.v2.model.azure_credentials_update import AzureCredentialsUpdate
    from datadog_api_client_actions.v2.model.azure_integration_type import AzureIntegrationType
    from datadog_api_client_actions.v2.model.azure_tenant_update import AzureTenantUpdate


class AzureIntegrationUpdate(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_actions.v2.model.azure_credentials_update import AzureCredentialsUpdate
        from datadog_api_client_actions.v2.model.azure_integration_type import AzureIntegrationType

        return {
            "credentials": (AzureCredentialsUpdate,),
            "type": (AzureIntegrationType,),
        }

    attribute_map = {
        "credentials": "credentials",
        "type": "type",
    }

    def __init__(
        self_,
        type: AzureIntegrationType,
        credentials: Union[AzureCredentialsUpdate, AzureTenantUpdate, UnsetType] = unset,
        **kwargs,
    ):
        """
        The definition of the ``AzureIntegrationUpdate`` object.

        :param credentials: The definition of the ``AzureCredentialsUpdate`` object.
        :type credentials: AzureCredentialsUpdate, optional

        :param type: The definition of the ``AzureIntegrationType`` object.
        :type type: AzureIntegrationType
        """
        if credentials is not unset:
            kwargs["credentials"] = credentials
        super().__init__(kwargs)

        self_.type = type
