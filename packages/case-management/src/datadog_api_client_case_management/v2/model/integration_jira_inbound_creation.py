# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class IntegrationJiraInboundCreation(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "enabled": (bool,),
            "work_type_id": (str,),
        }

    attribute_map = {
        "enabled": "enabled",
        "work_type_id": "work_type_id",
    }

    def __init__(self_, enabled: Union[bool, UnsetType] = unset, work_type_id: Union[str, UnsetType] = unset, **kwargs):
        """
        Configuration for creating Datadog work items from incoming Jira issues using the project's pinned Jira integration template.

        :param enabled: Whether inbound Jira issue creation is enabled for this project.
        :type enabled: bool, optional

        :param work_type_id: Work item type identifier assigned to work items created from Jira issues.
        :type work_type_id: str, optional
        """
        if enabled is not unset:
            kwargs["enabled"] = enabled
        if work_type_id is not unset:
            kwargs["work_type_id"] = work_type_id
        super().__init__(kwargs)
