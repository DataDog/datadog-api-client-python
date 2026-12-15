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
    from datadog_api_client_metrics.v2.model.metrics_and_metric_tag_configurations import (
        MetricsAndMetricTagConfigurations,
    )
    from datadog_api_client_metrics.v2.model.metric_ingested_indexed_volume import MetricIngestedIndexedVolume
    from datadog_api_client_metrics.v2.model.metrics_list_response_links import MetricsListResponseLinks
    from datadog_api_client_metrics.v2.model.metric_pagination_meta import MetricPaginationMeta
    from datadog_api_client_metrics.v2.model.metric import Metric
    from datadog_api_client_metrics.v2.model.metric_tag_configuration import MetricTagConfiguration
    from datadog_api_client_metrics.v2.model.generated_metric import GeneratedMetric


class MetricsAndMetricTagConfigurationsResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_metrics.v2.model.metrics_and_metric_tag_configurations import (
            MetricsAndMetricTagConfigurations,
        )
        from datadog_api_client_metrics.v2.model.metric_ingested_indexed_volume import MetricIngestedIndexedVolume
        from datadog_api_client_metrics.v2.model.metrics_list_response_links import MetricsListResponseLinks
        from datadog_api_client_metrics.v2.model.metric_pagination_meta import MetricPaginationMeta

        return {
            "data": ([MetricsAndMetricTagConfigurations],),
            "included": ([MetricIngestedIndexedVolume],),
            "links": (MetricsListResponseLinks,),
            "meta": (MetricPaginationMeta,),
        }

    attribute_map = {
        "data": "data",
        "included": "included",
        "links": "links",
        "meta": "meta",
    }

    def __init__(
        self_,
        data: Union[
            List[Union[MetricsAndMetricTagConfigurations, Metric, MetricTagConfiguration, GeneratedMetric]], UnsetType
        ] = unset,
        included: Union[List[MetricIngestedIndexedVolume], UnsetType] = unset,
        links: Union[MetricsListResponseLinks, UnsetType] = unset,
        meta: Union[MetricPaginationMeta, UnsetType] = unset,
        **kwargs,
    ):
        """
        Response object that includes metrics and metric tag configurations.

        :param data: Array of metrics, metric tag configurations, and generated metrics.
        :type data: [MetricsAndMetricTagConfigurations], optional

        :param included: Array of metric volume resources included when requested with ``include=metric_volumes``.
        :type included: [MetricIngestedIndexedVolume], optional

        :param links: Pagination links. Only present if pagination query parameters were provided.
        :type links: MetricsListResponseLinks, optional

        :param meta: Response metadata object.
        :type meta: MetricPaginationMeta, optional
        """
        if data is not unset:
            kwargs["data"] = data
        if included is not unset:
            kwargs["included"] = included
        if links is not unset:
            kwargs["links"] = links
        if meta is not unset:
            kwargs["meta"] = meta
        super().__init__(kwargs)
