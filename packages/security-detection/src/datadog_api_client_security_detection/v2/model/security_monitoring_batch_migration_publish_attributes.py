# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
    UUID,
)


class SecurityMonitoringBatchMigrationPublishAttributes(ModelNormal):
    validations = {
        "resource_ids": {
            "max_items": 1000,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "resource_ids": ([UUID],),
        }

    attribute_map = {
        "resource_ids": "resourceIds",
    }

    def __init__(self_, resource_ids: Union[List[UUID], UnsetType] = unset, **kwargs):
        """
        Attributes of the batch migration publish request.

        :param resource_ids: Unique UUIDs of the resources to publish. Up to 1000 IDs. When omitted or empty,
            every ``completed`` resource of the batch migration is published.
        :type resource_ids: [UUID], optional
        """
        if resource_ids is not unset:
            kwargs["resource_ids"] = resource_ids
        super().__init__(kwargs)
