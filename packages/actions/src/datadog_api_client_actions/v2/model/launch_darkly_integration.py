# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_actions.v2.model.launch_darkly_credentials import LaunchDarklyCredentials
    from datadog_api_client_actions.v2.model.launch_darkly_integration_type import LaunchDarklyIntegrationType
    from datadog_api_client_actions.v2.model.launch_darkly_api_key import LaunchDarklyAPIKey


class LaunchDarklyIntegration(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_actions.v2.model.launch_darkly_credentials import LaunchDarklyCredentials
        from datadog_api_client_actions.v2.model.launch_darkly_integration_type import LaunchDarklyIntegrationType

        return {
            "credentials": (LaunchDarklyCredentials,),
            "type": (LaunchDarklyIntegrationType,),
        }

    attribute_map = {
        "credentials": "credentials",
        "type": "type",
    }

    def __init__(
        self_,
        credentials: Union[LaunchDarklyCredentials, LaunchDarklyAPIKey],
        type: LaunchDarklyIntegrationType,
        **kwargs,
    ):
        """
        The definition of the ``LaunchDarklyIntegration`` object.

        :param credentials: The definition of the ``LaunchDarklyCredentials`` object.
        :type credentials: LaunchDarklyCredentials

        :param type: The definition of the ``LaunchDarklyIntegrationType`` object.
        :type type: LaunchDarklyIntegrationType
        """
        super().__init__(kwargs)

        self_.credentials = credentials
        self_.type = type
