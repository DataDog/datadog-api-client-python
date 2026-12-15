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
    from datadog_api_client_case_management.v2.model.cases_response_meta import CasesResponseMeta


class CasesResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_case_management.v2.model.case import Case
        from datadog_api_client_case_management.v2.model.case_included_user import CaseIncludedUser
        from datadog_api_client_case_management.v2.model.cases_response_meta import CasesResponseMeta

        return {
            "data": ([Case],),
            "included": ([CaseIncludedUser],),
            "meta": (CasesResponseMeta,),
        }

    attribute_map = {
        "data": "data",
        "included": "included",
        "meta": "meta",
    }

    def __init__(
        self_,
        data: Union[List[Case], UnsetType] = unset,
        included: Union[List[CaseIncludedUser], UnsetType] = unset,
        meta: Union[CasesResponseMeta, UnsetType] = unset,
        **kwargs,
    ):
        """
        Response with work items

        :param data: Work items response data
        :type data: [Case], optional

        :param included: Users referenced by the ``assignee`` , ``created_by`` and ``modified_by`` relationships of the work items, with their name, email and handle.
        :type included: [CaseIncludedUser], optional

        :param meta: Work items response metadata
        :type meta: CasesResponseMeta, optional
        """
        if data is not unset:
            kwargs["data"] = data
        if included is not unset:
            kwargs["included"] = included
        if meta is not unset:
            kwargs["meta"] = meta
        super().__init__(kwargs)
