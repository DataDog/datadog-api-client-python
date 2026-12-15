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
    from datadog_api_client_case_management.v2.model.case_investigation_notebook_resource_type import (
        CaseInvestigationNotebookResourceType,
    )


class CaseInvestigationNotebookCreateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_case_management.v2.model.case_investigation_notebook_resource_type import (
            CaseInvestigationNotebookResourceType,
        )

        return {
            "type": (CaseInvestigationNotebookResourceType,),
        }

    attribute_map = {
        "type": "type",
    }

    def __init__(self_, type: CaseInvestigationNotebookResourceType, **kwargs):
        """
        Case investigation notebook creation data.

        :param type: Case investigation notebook resource type.
        :type type: CaseInvestigationNotebookResourceType
        """
        super().__init__(kwargs)

        self_.type = type
