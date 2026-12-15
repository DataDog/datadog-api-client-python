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
    from datadog_api_client_status_pages.v2.model.create_backfilled_degradation_request_data_relationships_template_data import (
        CreateBackfilledDegradationRequestDataRelationshipsTemplateData,
    )


class CreateBackfilledDegradationRequestDataRelationshipsTemplate(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_status_pages.v2.model.create_backfilled_degradation_request_data_relationships_template_data import (
            CreateBackfilledDegradationRequestDataRelationshipsTemplateData,
        )

        return {
            "data": (CreateBackfilledDegradationRequestDataRelationshipsTemplateData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: CreateBackfilledDegradationRequestDataRelationshipsTemplateData, **kwargs):
        """
        The template used to create the backfilled degradation.

        :param data: The data object identifying the template used to create the backfilled degradation.
        :type data: CreateBackfilledDegradationRequestDataRelationshipsTemplateData
        """
        super().__init__(kwargs)

        self_.data = data
