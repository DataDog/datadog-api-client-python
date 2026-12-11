# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_integrations.v2.model.jira_account_data import JiraAccountData


class JiraAccountRelationship(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_integrations.v2.model.jira_account_data import JiraAccountData

        return {
            "data": (JiraAccountData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: JiraAccountData, **kwargs):
        """
        Relationship to a Jira account

        :param data: Data object for a Jira account
        :type data: JiraAccountData
        """
        super().__init__(kwargs)

        self_.data = data
