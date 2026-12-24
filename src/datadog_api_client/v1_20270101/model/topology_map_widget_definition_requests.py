# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class TopologyMapWidgetDefinitionRequests(ModelComposed):
    def __init__(self, **kwargs):
        """
        Topology request or list of custom topology requests to display in the widget.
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
        from datadog_api_client.v1_20270101.model.service_map_topology_request import ServiceMapTopologyRequest
        from datadog_api_client.v1_20270101.model.data_streams_topology_request import DataStreamsTopologyRequest
        from datadog_api_client.v1_20270101.model.network_path_topology_request import NetworkPathTopologyRequest
        from datadog_api_client.v1_20270101.model.data_observability_lineage_topology_request import (
            DataObservabilityLineageTopologyRequest,
        )
        from datadog_api_client.v1_20270101.model.custom_topology_map_tile_def_request import (
            CustomTopologyMapTileDefRequest,
        )

        return {
            "oneOf": [
                [ServiceMapTopologyRequest],
                [DataStreamsTopologyRequest],
                [NetworkPathTopologyRequest],
                [DataObservabilityLineageTopologyRequest],
                [CustomTopologyMapTileDefRequest],
            ],
        }
