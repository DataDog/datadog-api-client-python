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
    from datadog_api_client_case_management.v2.model.case import Case
    from datadog_api_client_case_management.v2.model.case_included_user import CaseIncludedUser


class CaseResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_case_management.v2.model.case import Case
        from datadog_api_client_case_management.v2.model.case_included_user import CaseIncludedUser

        return {
            "data": (Case,),
            "included": ([CaseIncludedUser],),
        }

    attribute_map = {
        "data": "data",
        "included": "included",
    }

    def __init__(
        self_,
        data: Union[Case, UnsetType] = unset,
        included: Union[List[CaseIncludedUser], UnsetType] = unset,
        **kwargs,
    ):
        """
        Work item response

        :param data: A work item
        :type data: Case, optional

        :param included: Users referenced by the ``assignee`` , ``created_by`` and ``modified_by`` relationships of the work item, with their name, email and handle.
        :type included: [CaseIncludedUser], optional
        """
        if data is not unset:
            kwargs["data"] = data
        if included is not unset:
            kwargs["included"] = included
        super().__init__(kwargs)
