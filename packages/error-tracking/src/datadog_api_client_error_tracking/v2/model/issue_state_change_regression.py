# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    unset,
    UnsetType,
)


class IssueStateChangeRegression(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "regressed_at": (datetime,),
            "regressed_at_version": (str,),
            "resolved_at": (datetime,),
        }

    attribute_map = {
        "regressed_at": "regressed_at",
        "regressed_at_version": "regressed_at_version",
        "resolved_at": "resolved_at",
    }

    def __init__(
        self_,
        regressed_at: Union[datetime, UnsetType] = unset,
        regressed_at_version: Union[str, UnsetType] = unset,
        resolved_at: Union[datetime, UnsetType] = unset,
        **kwargs,
    ):
        """
        The regression that reopened the issue.

        :param regressed_at: Timestamp when the issue regressed.
        :type regressed_at: datetime, optional

        :param regressed_at_version: Version in which the issue regressed.
        :type regressed_at_version: str, optional

        :param resolved_at: Timestamp when the issue was resolved before the regression.
        :type resolved_at: datetime, optional
        """
        if regressed_at is not unset:
            kwargs["regressed_at"] = regressed_at
        if regressed_at_version is not unset:
            kwargs["regressed_at_version"] = regressed_at_version
        if resolved_at is not unset:
            kwargs["resolved_at"] = resolved_at
        super().__init__(kwargs)
