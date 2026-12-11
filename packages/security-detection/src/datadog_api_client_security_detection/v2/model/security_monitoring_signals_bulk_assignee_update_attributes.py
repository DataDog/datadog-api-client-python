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


class SecurityMonitoringSignalsBulkAssigneeUpdateAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "assignee": (str,),
            "version": (int,),
        }

    attribute_map = {
        "assignee": "assignee",
        "version": "version",
    }

    def __init__(self_, assignee: str, version: Union[int, UnsetType] = unset, **kwargs):
        """
        Attributes describing the new assignees for a bulk signal update.

        :param assignee: UUID of the user to assign to the signal. Use an empty string to unassign.
        :type assignee: str

        :param version: Version of the updated signal. If server side version is higher, update will be rejected.
        :type version: int, optional
        """
        if version is not unset:
            kwargs["version"] = version
        super().__init__(kwargs)

        self_.assignee = assignee
