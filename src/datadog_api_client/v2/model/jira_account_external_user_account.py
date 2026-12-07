# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class JiraAccountExternalUserAccount(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "email": (str,),
            "name": (str,),
        }

    attribute_map = {
        "email": "email",
        "name": "name",
    }

    def __init__(self_, email: str, name: str, **kwargs):
        """
        The Atlassian user that authorized the OAuth 2.0 connection. Only present for accounts connected with OAuth 2.0.

        :param email: Email address of the Atlassian user
        :type email: str

        :param name: Display name of the Atlassian user
        :type name: str
        """
        super().__init__(kwargs)

        self_.email = email
        self_.name = name
