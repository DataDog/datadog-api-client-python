# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class AllListRequestVariants(ModelComposed):
    def __init__(self, **kwargs):
        """
        Request type union that contains the union of all possible List Stream Widget request types
        This includes both ListStreamRequest, which contains many request types all sharing the same shape,
        as well as other List Request variants that don't have the same shape

        :param columns: Columns to display.
        :type columns: [CompositeStreamRequestColumn]

        :param query: The set of composite queries that can be used in the list query API
            These query types do not define aggregations over the data
        :type query: ListCompositeQuery

        :param request_type: Request type discriminator.
        :type request_type: CompositeStreamRequestRequestType

        :param sort: List Stream Sort.
        :type sort: ListStreamSort, optional
        """
        super().__init__(kwargs)

    @cached_property
    def _composed_schemas(_):
        # we need this here to make our import statements work
        # we must store _composed_schemas in here so the code is only run
        # when we invoke this method. If we kept this at the class
        # level we would get an error because the class level
        # code would be run when this module is imported, and these composed
        # classes don't exist yet because their module has not finished
        # loading
        from datadog_api_client.v1_20270101.model.list_stream_request import ListStreamRequest
        from datadog_api_client.v1_20270101.model.composite_stream_request import CompositeStreamRequest
        from datadog_api_client.v1_20270101.model.dataset_list_request import DatasetListRequest
        from datadog_api_client.v1_20270101.model.infrastructure_list_request import InfrastructureListRequest

        return {
            "oneOf": [
                ListStreamRequest,
                CompositeStreamRequest,
                DatasetListRequest,
                InfrastructureListRequest,
            ],
        }
