# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.retention_query import RetentionQuery
    from datadog_api_client.v1_20270101.model.retention_curve_request_request_type import (
        RetentionCurveRequestRequestType,
    )
    from datadog_api_client.v1_20270101.model.request_style import RequestStyle


class RetentionCurveRequest(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.retention_query import RetentionQuery
        from datadog_api_client.v1_20270101.model.retention_curve_request_request_type import (
            RetentionCurveRequestRequestType,
        )
        from datadog_api_client.v1_20270101.model.request_style import RequestStyle

        return {
            "query": (RetentionQuery,),
            "request_type": (RetentionCurveRequestRequestType,),
            "style": (RequestStyle,),
        }

    attribute_map = {
        "query": "query",
        "request_type": "request_type",
        "style": "style",
    }

    def __init__(
        self_,
        query: RetentionQuery,
        request_type: RetentionCurveRequestRequestType,
        style: Union[RequestStyle, UnsetType] = unset,
        **kwargs,
    ):
        """
        Retention Curve Request.

        :param query: Retention Query.
        :type query: RetentionQuery

        :param request_type: Request type discriminator.
        :type request_type: RetentionCurveRequestRequestType

        :param style: Request Style.
        :type style: RequestStyle, optional
        """
        if style is not unset:
            kwargs["style"] = style
        super().__init__(kwargs)

        self_.query = query
        self_.request_type = request_type
