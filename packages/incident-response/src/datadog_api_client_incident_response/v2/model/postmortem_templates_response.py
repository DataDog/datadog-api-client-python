# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_incident_response.v2.model.postmortem_template_data_response import (
        PostmortemTemplateDataResponse,
    )


class PostmortemTemplatesResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_incident_response.v2.model.postmortem_template_data_response import (
            PostmortemTemplateDataResponse,
        )

        return {
            "data": ([PostmortemTemplateDataResponse],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: List[PostmortemTemplateDataResponse], **kwargs):
        """
        Response containing a list of postmortem templates.

        :param data: An array of postmortem template data objects.
        :type data: [PostmortemTemplateDataResponse]
        """
        super().__init__(kwargs)

        self_.data = data
