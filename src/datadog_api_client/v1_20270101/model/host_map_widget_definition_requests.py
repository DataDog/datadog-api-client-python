# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class HostMapWidgetDefinitionRequests(ModelComposed):
    def __init__(self, **kwargs):
        """
        List of widget requests.

        :param fill: Product type for combining the data-specific part of a widget request with the widget-specific part
        :type fill: HostmapTileDefFillRequest, optional

        :param size: Metric Request.
        :type size: MetricRequest, optional

        :param child: Request definition for infrastructure-backed host map widgets supporting entity filtering, hierarchical grouping, and scalar metrics.
        :type child: HostmapInfrastructureRequest, optional

        :param conditional_formats: Conditional formatting rules.
        :type conditional_formats: [ThresholdFormattingRule], optional

        :param enrichments: Additional requests on related datasources that are joined to the entity.
            These provide additional data used to define dimensions of the map, like the color.
        :type enrichments: [HostmapScalarFormulaRequest]

        :param filter: Filter string to apply to infrastructure entities (for example, `env:prod` or `cloud_provider:aws`).
        :type filter: str, optional

        :param group_by: Determines how nodes are organized in the map.
            The hierarchy of grouping is implied by the ordering in the array.
        :type group_by: [HostmapGroupBy], optional

        :param no_group_hosts: Whether to show nodes without group assignments.
        :type no_group_hosts: bool, optional

        :param no_metric_hosts: Whether to show nodes without metric values.
        :type no_metric_hosts: bool, optional

        :param node_type: Hostmap Node Type.
        :type node_type: HostmapNodeType

        :param request_type: Request type discriminator.
        :type request_type: HostmapInfrastructureRequestRequestType

        :param style: Deprecated - Style applied to the legacy metric-based host map widget.
        :type style: HostmapStyle, optional

        :param limit: Limit.
        :type limit: float, optional

        :param projection: Projection for the DDSQL host map request. Maps dataset columns to map dimensions: `node` identifies the entity, repeated `group` entries define the grouping hierarchy (outermost first), and `fill`/`size` drive the tile color and size.
        :type projection: HostmapProjection

        :param query: Query that lists the rows of a published dataset (a DDSQL query) without aggregation.
        :type query: DatasetListQuery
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
        from datadog_api_client.v1_20270101.model.metric_hostmap_requests import MetricHostmapRequests
        from datadog_api_client.v1_20270101.model.hostmap_infrastructure_request import HostmapInfrastructureRequest
        from datadog_api_client.v1_20270101.model.hostmap_data_projection_request import HostmapDataProjectionRequest

        return {
            "oneOf": [
                MetricHostmapRequests,
                HostmapInfrastructureRequest,
                HostmapDataProjectionRequest,
            ],
        }
