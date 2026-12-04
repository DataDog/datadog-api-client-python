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
    from datadog_api_client_incident_response.v2.model.postmortem_template_data_response import (
        PostmortemTemplateDataResponse,
    )


class PostmortemTemplateResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_incident_response.v2.model.postmortem_template_data_response import (
            PostmortemTemplateDataResponse,
        )

        return {
            "data": (PostmortemTemplateDataResponse,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: PostmortemTemplateDataResponse, **kwargs):
        """
        Response containing a single postmortem template.

        :param data: Data object for a postmortem template returned in a response.
        :type data: PostmortemTemplateDataResponse
        """
        super().__init__(kwargs)

        self_.data = data
