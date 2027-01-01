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
    from datadog_api_client.v1_20270101.model.infrastructure_list_query_data_source import (
        InfrastructureListQueryDataSource,
    )
    from datadog_api_client.v1_20270101.model.container_view import ContainerView


class InfrastructureListQuery(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.infrastructure_list_query_data_source import (
            InfrastructureListQueryDataSource,
        )
        from datadog_api_client.v1_20270101.model.container_view import ContainerView

        return {
            "data_source": (InfrastructureListQueryDataSource,),
            "query_string": (str,),
            "resource_type": (ContainerView,),
        }

    attribute_map = {
        "data_source": "data_source",
        "query_string": "query_string",
        "resource_type": "resource_type",
    }

    def __init__(
        self_,
        data_source: InfrastructureListQueryDataSource,
        query_string: str,
        resource_type: Union[ContainerView, str],
        **kwargs,
    ):
        """
        Infrastructure List Query.

        :param data_source: Data source for the query.
        :type data_source: InfrastructureListQueryDataSource

        :param query_string: Events-syntax search string used to filter the listed resources
        :type query_string: str

        :param resource_type: The set of resource kinds that can be surfaced in the container orchestration widgets.
            It doesn't include image-centric views from the Live Processes product yet.
        :type resource_type: ContainerView
        """
        super().__init__(kwargs)

        self_.data_source = data_source
        self_.query_string = query_string
        self_.resource_type = resource_type
