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
    from datadog_api_client_security_findings.v2.model.security_findings_search_request_data import (
        SecurityFindingsSearchRequestData,
    )


class SecurityFindingsSearchRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_findings.v2.model.security_findings_search_request_data import (
            SecurityFindingsSearchRequestData,
        )

        return {
            "data": (SecurityFindingsSearchRequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[SecurityFindingsSearchRequestData, UnsetType] = unset, **kwargs):
        """
        The request body for searching security findings.

        :param data: Request data for searching security findings.
        :type data: SecurityFindingsSearchRequestData, optional
        """
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
