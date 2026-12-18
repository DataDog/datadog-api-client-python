# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    UUID,
)


class ExperimentsUpdateExperimentHoldoutOrderV2RequestDataAttributes(ModelNormal):
    validations = {
        "holdout_ids": {
            "min_items": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "holdout_ids": ([UUID],),
        }

    attribute_map = {
        "holdout_ids": "holdout_ids",
    }

    def __init__(self_, holdout_ids: List[UUID], **kwargs):
        """
        Complete ordered list of active managed selective holdout UUIDs.

        :param holdout_ids: Non-empty ordered list of distinct managed selective holdout UUIDs.
        :type holdout_ids: [UUID]
        """
        super().__init__(kwargs)

        self_.holdout_ids = holdout_ids
