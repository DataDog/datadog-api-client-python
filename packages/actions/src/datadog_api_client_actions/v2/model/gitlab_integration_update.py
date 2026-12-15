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
    from datadog_api_client_actions.v2.model.gitlab_credentials_update import GitlabCredentialsUpdate
    from datadog_api_client_actions.v2.model.gitlab_integration_type import GitlabIntegrationType
    from datadog_api_client_actions.v2.model.gitlab_api_key_update import GitlabAPIKeyUpdate


class GitlabIntegrationUpdate(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_actions.v2.model.gitlab_credentials_update import GitlabCredentialsUpdate
        from datadog_api_client_actions.v2.model.gitlab_integration_type import GitlabIntegrationType

        return {
            "credentials": (GitlabCredentialsUpdate,),
            "type": (GitlabIntegrationType,),
        }

    attribute_map = {
        "credentials": "credentials",
        "type": "type",
    }

    def __init__(
        self_,
        type: GitlabIntegrationType,
        credentials: Union[GitlabCredentialsUpdate, GitlabAPIKeyUpdate, UnsetType] = unset,
        **kwargs,
    ):
        """
        The definition of the ``GitlabIntegrationUpdate`` object.

        :param credentials: The definition of the ``GitlabCredentialsUpdate`` object.
        :type credentials: GitlabCredentialsUpdate, optional

        :param type: The definition of the ``GitlabIntegrationType`` object.
        :type type: GitlabIntegrationType
        """
        if credentials is not unset:
            kwargs["credentials"] = credentials
        super().__init__(kwargs)

        self_.type = type
