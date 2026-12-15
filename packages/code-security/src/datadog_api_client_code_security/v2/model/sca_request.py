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
    from datadog_api_client_code_security.v2.model.sca_request_data import ScaRequestData


class ScaRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_code_security.v2.model.sca_request_data import ScaRequestData

        return {
            "data": (ScaRequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[ScaRequestData, UnsetType] = unset, **kwargs):
        """
        The top-level request object for submitting a Software Composition Analysis (SCA) scan result.

        :param data: The data object in an SCA request, containing the dependency graph attributes and request type.
        :type data: ScaRequestData, optional
        """
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
