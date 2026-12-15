# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_security_detection.v2.model.notification_rule import NotificationRule


class NotificationRulesListResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_detection.v2.model.notification_rule import NotificationRule

        return {
            "data": ([NotificationRule],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[List[NotificationRule], UnsetType] = unset, **kwargs):
        """
        The list of notification rules.

        :param data:
        :type data: [NotificationRule], optional
        """
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
