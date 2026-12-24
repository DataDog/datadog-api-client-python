# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.cohort_query import CohortQuery
    from datadog_api_client.v1_20270101.model.cohort_request_request_type import CohortRequestRequestType
    from datadog_api_client.v1_20270101.model.rum_cohort_query import RumCohortQuery
    from datadog_api_client.v1_20270101.model.product_analytics_cohort_query import ProductAnalyticsCohortQuery


class CohortRequest(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.cohort_query import CohortQuery
        from datadog_api_client.v1_20270101.model.cohort_request_request_type import CohortRequestRequestType

        return {
            "query": (CohortQuery,),
            "request_type": (CohortRequestRequestType,),
        }

    attribute_map = {
        "query": "query",
        "request_type": "request_type",
    }

    def __init__(
        self_,
        query: Union[CohortQuery, RumCohortQuery, ProductAnalyticsCohortQuery],
        request_type: CohortRequestRequestType,
        **kwargs,
    ):
        """
        Cohort Request.

        :param query: Cohort Query.
        :type query: CohortQuery

        :param request_type: Request type discriminator.
        :type request_type: CohortRequestRequestType
        """
        super().__init__(kwargs)

        self_.query = query
        self_.request_type = request_type
