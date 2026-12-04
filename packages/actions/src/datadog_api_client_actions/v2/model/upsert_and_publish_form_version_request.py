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
    from datadog_api_client_actions.v2.model.upsert_and_publish_form_version_data import UpsertAndPublishFormVersionData


class UpsertAndPublishFormVersionRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_actions.v2.model.upsert_and_publish_form_version_data import (
            UpsertAndPublishFormVersionData,
        )

        return {
            "data": (UpsertAndPublishFormVersionData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: UpsertAndPublishFormVersionData, **kwargs):
        """
        A request to upsert and publish a form version in a single transaction.

        :param data: The data for upserting and publishing a form version.
        :type data: UpsertAndPublishFormVersionData
        """
        super().__init__(kwargs)

        self_.data = data
