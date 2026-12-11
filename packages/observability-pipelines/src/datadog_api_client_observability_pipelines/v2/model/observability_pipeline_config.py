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
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_anomaly_detection import (
        ObservabilityPipelineAnomalyDetection,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_config_destination_item import (
        ObservabilityPipelineConfigDestinationItem,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_config_pipeline_type import (
        ObservabilityPipelineConfigPipelineType,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_config_processor_group import (
        ObservabilityPipelineConfigProcessorGroup,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_config_source_item import (
        ObservabilityPipelineConfigSourceItem,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_elasticsearch_destination import (
        ObservabilityPipelineElasticsearchDestination,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_http_client_destination import (
        ObservabilityPipelineHttpClientDestination,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_amazon_open_search_destination import (
        ObservabilityPipelineAmazonOpenSearchDestination,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_amazon_s3_destination import (
        ObservabilityPipelineAmazonS3Destination,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_amazon_s3_generic_destination import (
        ObservabilityPipelineAmazonS3GenericDestination,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_amazon_security_lake_destination import (
        ObservabilityPipelineAmazonSecurityLakeDestination,
    )
    from datadog_api_client_observability_pipelines.v2.model.azure_storage_destination import AzureStorageDestination
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_azure_data_explorer_destination import (
        ObservabilityPipelineAzureDataExplorerDestination,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_clickhouse_destination import (
        ObservabilityPipelineClickhouseDestination,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_cloud_prem_destination import (
        ObservabilityPipelineCloudPremDestination,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_crowd_strike_next_gen_siem_destination import (
        ObservabilityPipelineCrowdStrikeNextGenSiemDestination,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_datadog_logs_destination import (
        ObservabilityPipelineDatadogLogsDestination,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_google_chronicle_destination import (
        ObservabilityPipelineGoogleChronicleDestination,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_google_cloud_storage_destination import (
        ObservabilityPipelineGoogleCloudStorageDestination,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_google_pub_sub_destination import (
        ObservabilityPipelineGooglePubSubDestination,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_kafka_destination import (
        ObservabilityPipelineKafkaDestination,
    )
    from datadog_api_client_observability_pipelines.v2.model.microsoft_sentinel_destination import (
        MicrosoftSentinelDestination,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_new_relic_destination import (
        ObservabilityPipelineNewRelicDestination,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_open_search_destination import (
        ObservabilityPipelineOpenSearchDestination,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_rsyslog_destination import (
        ObservabilityPipelineRsyslogDestination,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_sentinel_one_destination import (
        ObservabilityPipelineSentinelOneDestination,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_socket_destination import (
        ObservabilityPipelineSocketDestination,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_splunk_hec_destination import (
        ObservabilityPipelineSplunkHecDestination,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_sumo_logic_destination import (
        ObservabilityPipelineSumoLogicDestination,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_syslog_ng_destination import (
        ObservabilityPipelineSyslogNgDestination,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_databricks_zerobus_destination import (
        ObservabilityPipelineDatabricksZerobusDestination,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_datadog_metrics_destination import (
        ObservabilityPipelineDatadogMetricsDestination,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_prometheus_remote_write_destination import (
        ObservabilityPipelinePrometheusRemoteWriteDestination,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_splunk_hec_metrics_destination import (
        ObservabilityPipelineSplunkHecMetricsDestination,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_opentelemetry_destination import (
        ObservabilityPipelineOpentelemetryDestination,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_datadog_traces_destination import (
        ObservabilityPipelineDatadogTracesDestination,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_datadog_agent_source import (
        ObservabilityPipelineDatadogAgentSource,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_opentelemetry_source import (
        ObservabilityPipelineOpentelemetrySource,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_amazon_data_firehose_source import (
        ObservabilityPipelineAmazonDataFirehoseSource,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_amazon_s3_source import (
        ObservabilityPipelineAmazonS3Source,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_crowd_strike_fdr_source import (
        ObservabilityPipelineCrowdStrikeFdrSource,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_fluent_bit_source import (
        ObservabilityPipelineFluentBitSource,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_fluentd_source import (
        ObservabilityPipelineFluentdSource,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_google_pub_sub_source import (
        ObservabilityPipelineGooglePubSubSource,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_http_client_source import (
        ObservabilityPipelineHttpClientSource,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_http_server_source import (
        ObservabilityPipelineHttpServerSource,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_kafka_source import (
        ObservabilityPipelineKafkaSource,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_logstash_source import (
        ObservabilityPipelineLogstashSource,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_rsyslog_source import (
        ObservabilityPipelineRsyslogSource,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_socket_source import (
        ObservabilityPipelineSocketSource,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_splunk_hec_source import (
        ObservabilityPipelineSplunkHecSource,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_splunk_tcp_source import (
        ObservabilityPipelineSplunkTcpSource,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_sumo_logic_source import (
        ObservabilityPipelineSumoLogicSource,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_syslog_ng_source import (
        ObservabilityPipelineSyslogNgSource,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_websocket_source import (
        ObservabilityPipelineWebsocketSource,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_prometheus_remote_write_source import (
        ObservabilityPipelinePrometheusRemoteWriteSource,
    )


class ObservabilityPipelineConfig(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_anomaly_detection import (
            ObservabilityPipelineAnomalyDetection,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_config_destination_item import (
            ObservabilityPipelineConfigDestinationItem,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_config_pipeline_type import (
            ObservabilityPipelineConfigPipelineType,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_config_processor_group import (
            ObservabilityPipelineConfigProcessorGroup,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_config_source_item import (
            ObservabilityPipelineConfigSourceItem,
        )

        return {
            "anomaly_detection": (ObservabilityPipelineAnomalyDetection,),
            "destinations": ([ObservabilityPipelineConfigDestinationItem],),
            "end_to_end_acknowledgements": (bool,),
            "pipeline_type": (ObservabilityPipelineConfigPipelineType,),
            "processor_groups": ([ObservabilityPipelineConfigProcessorGroup],),
            "processors": ([ObservabilityPipelineConfigProcessorGroup],),
            "sources": ([ObservabilityPipelineConfigSourceItem],),
            "ui_metadata": (str,),
            "use_legacy_search_syntax": (bool,),
        }

    attribute_map = {
        "anomaly_detection": "anomaly_detection",
        "destinations": "destinations",
        "end_to_end_acknowledgements": "end_to_end_acknowledgements",
        "pipeline_type": "pipeline_type",
        "processor_groups": "processor_groups",
        "processors": "processors",
        "sources": "sources",
        "ui_metadata": "ui_metadata",
        "use_legacy_search_syntax": "use_legacy_search_syntax",
    }

    def __init__(
        self_,
        destinations: List[
            Union[
                ObservabilityPipelineConfigDestinationItem,
                ObservabilityPipelineElasticsearchDestination,
                ObservabilityPipelineHttpClientDestination,
                ObservabilityPipelineAmazonOpenSearchDestination,
                ObservabilityPipelineAmazonS3Destination,
                ObservabilityPipelineAmazonS3GenericDestination,
                ObservabilityPipelineAmazonSecurityLakeDestination,
                AzureStorageDestination,
                ObservabilityPipelineAzureDataExplorerDestination,
                ObservabilityPipelineClickhouseDestination,
                ObservabilityPipelineCloudPremDestination,
                ObservabilityPipelineCrowdStrikeNextGenSiemDestination,
                ObservabilityPipelineDatadogLogsDestination,
                ObservabilityPipelineGoogleChronicleDestination,
                ObservabilityPipelineGoogleCloudStorageDestination,
                ObservabilityPipelineGooglePubSubDestination,
                ObservabilityPipelineKafkaDestination,
                MicrosoftSentinelDestination,
                ObservabilityPipelineNewRelicDestination,
                ObservabilityPipelineOpenSearchDestination,
                ObservabilityPipelineRsyslogDestination,
                ObservabilityPipelineSentinelOneDestination,
                ObservabilityPipelineSocketDestination,
                ObservabilityPipelineSplunkHecDestination,
                ObservabilityPipelineSumoLogicDestination,
                ObservabilityPipelineSyslogNgDestination,
                ObservabilityPipelineDatabricksZerobusDestination,
                ObservabilityPipelineDatadogMetricsDestination,
                ObservabilityPipelinePrometheusRemoteWriteDestination,
                ObservabilityPipelineSplunkHecMetricsDestination,
                ObservabilityPipelineOpentelemetryDestination,
                ObservabilityPipelineDatadogTracesDestination,
            ]
        ],
        sources: List[
            Union[
                ObservabilityPipelineConfigSourceItem,
                ObservabilityPipelineDatadogAgentSource,
                ObservabilityPipelineOpentelemetrySource,
                ObservabilityPipelineAmazonDataFirehoseSource,
                ObservabilityPipelineAmazonS3Source,
                ObservabilityPipelineCrowdStrikeFdrSource,
                ObservabilityPipelineFluentBitSource,
                ObservabilityPipelineFluentdSource,
                ObservabilityPipelineGooglePubSubSource,
                ObservabilityPipelineHttpClientSource,
                ObservabilityPipelineHttpServerSource,
                ObservabilityPipelineKafkaSource,
                ObservabilityPipelineLogstashSource,
                ObservabilityPipelineRsyslogSource,
                ObservabilityPipelineSocketSource,
                ObservabilityPipelineSplunkHecSource,
                ObservabilityPipelineSplunkTcpSource,
                ObservabilityPipelineSumoLogicSource,
                ObservabilityPipelineSyslogNgSource,
                ObservabilityPipelineWebsocketSource,
                ObservabilityPipelinePrometheusRemoteWriteSource,
            ]
        ],
        anomaly_detection: Union[ObservabilityPipelineAnomalyDetection, UnsetType] = unset,
        end_to_end_acknowledgements: Union[bool, UnsetType] = unset,
        pipeline_type: Union[ObservabilityPipelineConfigPipelineType, UnsetType] = unset,
        processor_groups: Union[List[ObservabilityPipelineConfigProcessorGroup], UnsetType] = unset,
        processors: Union[List[ObservabilityPipelineConfigProcessorGroup], UnsetType] = unset,
        ui_metadata: Union[str, UnsetType] = unset,
        use_legacy_search_syntax: Union[bool, UnsetType] = unset,
        **kwargs,
    ):
        """
        Specifies the pipeline's configuration, including its sources, processors, and destinations.

        :param anomaly_detection: Anomaly detection settings for the pipeline.
            Only applies to ``logs`` pipelines. Requires Observability Pipelines Worker 2.25 or later.
        :type anomaly_detection: ObservabilityPipelineAnomalyDetection, optional

        :param destinations: A list of destination components where processed logs are sent.
        :type destinations: [ObservabilityPipelineConfigDestinationItem]

        :param end_to_end_acknowledgements: Set to ``true`` to enable end-to-end acknowledgments for the pipeline.
            Requires Observability Pipelines Worker 2.14 or later.
        :type end_to_end_acknowledgements: bool, optional

        :param pipeline_type: The type of data being ingested. Defaults to ``logs`` if not specified.
        :type pipeline_type: ObservabilityPipelineConfigPipelineType, optional

        :param processor_groups: A list of processor groups that transform or enrich log data.
        :type processor_groups: [ObservabilityPipelineConfigProcessorGroup], optional

        :param processors: A list of processor groups that transform or enrich log data.

            **Deprecated:** This field is deprecated, you should now use the processor_groups field. **Deprecated**.
        :type processors: [ObservabilityPipelineConfigProcessorGroup], optional

        :param sources: A list of configured data sources for the pipeline.
        :type sources: [ObservabilityPipelineConfigSourceItem]

        :param ui_metadata: Optional base64-encoded metadata used for UI rendering. Treat this value as opaque and do not edit it manually.
            Preserve the exact value returned by the API when updating a pipeline. Omit it to remove the UI rendering hints.
            The decoded JSON object must not exceed 10,240 bytes. Invalid metadata is discarded without rejecting an otherwise valid pipeline.
        :type ui_metadata: str, optional

        :param use_legacy_search_syntax: Set to ``true`` to continue using the legacy search syntax while migrating filter queries. After migrating all queries to the new syntax, set to ``false``.
            The legacy syntax is deprecated and will eventually be removed.
            Requires Observability Pipelines Worker 2.11 or later.
            Only applies to ``logs`` pipelines. This field is ignored for ``metrics`` and ``traces`` pipelines.
            See `Upgrade Your Filter Queries to the New Search Syntax <https://docs.datadoghq.com/observability_pipelines/guide/upgrade_your_filter_queries_to_the_new_search_syntax/>`_ for more information.
        :type use_legacy_search_syntax: bool, optional
        """
        if anomaly_detection is not unset:
            kwargs["anomaly_detection"] = anomaly_detection
        if end_to_end_acknowledgements is not unset:
            kwargs["end_to_end_acknowledgements"] = end_to_end_acknowledgements
        if pipeline_type is not unset:
            kwargs["pipeline_type"] = pipeline_type
        if processor_groups is not unset:
            kwargs["processor_groups"] = processor_groups
        if processors is not unset:
            kwargs["processors"] = processors
        if ui_metadata is not unset:
            kwargs["ui_metadata"] = ui_metadata
        if use_legacy_search_syntax is not unset:
            kwargs["use_legacy_search_syntax"] = use_legacy_search_syntax
        super().__init__(kwargs)

        self_.destinations = destinations
        self_.sources = sources
