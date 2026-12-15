# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelComposed,
    cached_property,
)


class GithubCredentialsUpdate(ModelComposed):
    def __init__(self, **kwargs):
        """
        Supported GitHub connection credentials for an update.

        :param github_app_id: The numeric ID of your GitHub App, found on the app settings page.
        :type github_app_id: GithubAppUpdateGithubAppId, optional

        :param github_installation_id: The installation ID from the URL after installing the app on your org: github.com/organizations/{org}/settings/installations/{id}
        :type github_installation_id: GithubAppUpdateGithubInstallationId, optional

        :param hostname: Override for GitHub Enterprise Server (leave blank for github.com).
        :type hostname: GithubAppUpdateHostname, optional

        :param private_key: PEM-encoded RSA private key generated from the GitHub App settings page.
        :type private_key: GithubAppUpdatePrivateKey, optional

        :param type: The credential type for `GithubApp`.
        :type type: GithubAppType

        :param access_token: GitHub personal access token.
        :type access_token: GithubPersonalAccessTokenUpdateAccessToken, optional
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
        from datadog_api_client_actions.v2.model.github_app_update import GithubAppUpdate
        from datadog_api_client_actions.v2.model.github_personal_access_token_update import (
            GithubPersonalAccessTokenUpdate,
        )

        return {
            "oneOf": [
                GithubAppUpdate,
                GithubPersonalAccessTokenUpdate,
            ],
        }
