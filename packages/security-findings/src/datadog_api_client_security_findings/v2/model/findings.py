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
    from datadog_api_client_security_findings.v2.model.finding_data import FindingData


class Findings(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_findings.v2.model.finding_data import FindingData

        return {
            "data": ([FindingData],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[List[FindingData], UnsetType] = unset, **kwargs):
        """
        A list of security findings.

        :param data: Array of security finding data objects.
        :type data: [FindingData], optional
        """
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
