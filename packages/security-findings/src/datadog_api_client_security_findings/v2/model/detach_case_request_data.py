# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_security_findings.v2.model.detach_case_request_data_relationships import (
        DetachCaseRequestDataRelationships,
    )
    from datadog_api_client_security_findings.v2.model.case_data_type import CaseDataType


class DetachCaseRequestData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_findings.v2.model.detach_case_request_data_relationships import (
            DetachCaseRequestDataRelationships,
        )
        from datadog_api_client_security_findings.v2.model.case_data_type import CaseDataType

        return {
            "id": (str,),
            "relationships": (DetachCaseRequestDataRelationships,),
            "type": (CaseDataType,),
        }

    attribute_map = {
        "id": "id",
        "relationships": "relationships",
        "type": "type",
    }

    def __init__(
        self_,
        type: CaseDataType,
        id: Union[str, UnsetType] = unset,
        relationships: Union[DetachCaseRequestDataRelationships, UnsetType] = unset,
        **kwargs,
    ):
        """
        Data for detaching security findings from their case.

        :param id: Optional identifier of the detachment request. The API doesn't use it to select a case: it detaches each security finding in ``relationships.findings`` from the case it's attached to.
        :type id: str, optional

        :param relationships: Relationships detaching security findings from their case.
        :type relationships: DetachCaseRequestDataRelationships, optional

        :param type: Cases resource type.
        :type type: CaseDataType
        """
        if id is not unset:
            kwargs["id"] = id
        if relationships is not unset:
            kwargs["relationships"] = relationships
        super().__init__(kwargs)

        self_.type = type
