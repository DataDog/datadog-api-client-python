# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelComposed,
    cached_property,
)


class ObservabilityPipelineConfigProcessorItem(ModelComposed):
    def __init__(self, **kwargs):
        """
        A processor for the pipeline.

        :param display_name: The display name for a component.
        :type display_name: str, optional

        :param enabled: Indicates whether the processor is enabled.
        :type enabled: bool

        :param id: The unique identifier for this component. Used in other parts of the pipeline to reference this component (for example, as the `input` to downstream components).
        :type id: str

        :param include: A Datadog search query used to determine which events should pass through the filter. Events that match this query continue to downstream components; others are dropped.
        :type include: str

        :param type: The processor type. The value should always be `filter`.
        :type type: ObservabilityPipelineFilterProcessorType

        :param variables: A list of environment variable mappings to apply to log fields.
        :type variables: [ObservabilityPipelineAddEnvVarsProcessorVariable]

        :param fields: A list of static fields (key-value pairs) that is added to each log event processed by this component.
        :type fields: [ObservabilityPipelineFieldValue]

        :param action: The action to take on tags with matching keys.
        :type action: ObservabilityPipelineDatadogTagsProcessorAction

        :param keys: A list of tag keys.
        :type keys: [str]

        :param mode: The processing mode.
        :type mode: ObservabilityPipelineDatadogTagsProcessorMode

        :param cache: Configuration for the cache used to detect duplicates.
        :type cache: ObservabilityPipelineDedupeProcessorCache, optional

        :param file: Defines a static enrichment table loaded from a CSV file.
        :type file: ObservabilityPipelineEnrichmentTableFile, optional

        :param geoip: Uses a GeoIP database to enrich logs based on an IP field.
        :type geoip: ObservabilityPipelineEnrichmentTableGeoIp, optional

        :param reference_table: Uses a Datadog reference table to enrich logs.
        :type reference_table: ObservabilityPipelineEnrichmentTableReferenceTable, optional

        :param target: Path where enrichment results should be stored in the log.
        :type target: str

        :param metrics: Configuration for generating individual metrics.
        :type metrics: [ObservabilityPipelineGeneratedMetric], optional

        :param keep_unmatched: Whether to keep an event that does not match any of the mapping filters.
        :type keep_unmatched: bool, optional

        :param mappings: A list of mapping rules to convert events to the OCSF format.
        :type mappings: [ObservabilityPipelineOcsfMapperProcessorMapping]

        :param disable_library_rules: If set to `true`, disables the default Grok rules provided by Datadog.
        :type disable_library_rules: bool, optional

        :param field: The log field to parse with the Grok rules.
        :type field: str, optional

        :param rules: The list of custom Grok parsing rules selected by either source field or include query. Omit to use only the Datadog library rules.
        :type rules: [ObservabilityPipelineParseGrokProcessorRuleItem], optional

        :param always_use_text_key: Whether to always use a text key for element content.
        :type always_use_text_key: bool, optional

        :param attr_prefix: The prefix to use for XML attributes in the parsed output.
        :type attr_prefix: str, optional

        :param include_attr: Whether to include XML attributes in the parsed output.
        :type include_attr: bool, optional

        :param parse_bool: Whether to parse boolean values from strings.
        :type parse_bool: bool, optional

        :param parse_null: Whether to parse null values.
        :type parse_null: bool, optional

        :param parse_number: Whether to parse numeric values from strings.
        :type parse_number: bool, optional

        :param text_key: The key name to use for text content within XML elements. Must be at least 1 character if specified.
        :type text_key: str, optional

        :param drop_events: If set to `true`, logs that match the quota filter and are sent after the quota is exceeded are dropped. Logs that do not match the filter continue through the pipeline. **Note**: You can set either `drop_events` or `overflow_action`, but not both.
        :type drop_events: bool, optional

        :param ignore_when_missing_partitions: If `true`, the processor skips quota checks when partition fields are missing from the logs.
        :type ignore_when_missing_partitions: bool, optional

        :param limit: The maximum amount of data or number of events allowed before the quota is enforced. Can be specified in bytes or events.
        :type limit: ObservabilityPipelineQuotaProcessorLimit

        :param name: Name of the quota.
        :type name: str

        :param overflow_action: The action to take when the quota or bucket limit is exceeded. Options:
            - `drop`: Drop the event.
            - `no_action`: Let the event pass through.
            - `overflow_routing`: Route to an overflow destination.

            When `overflow_routing` is used, there must be a destination whose `inputs` reference this processor with the `<processor-id>.overflow_events` suffix to route the overflowing events. Only the following destination types support overflow inputs: `amazon_s3_generic`, `amazon_s3`, `google_cloud_storage`, and `azure_storage`.
        :type overflow_action: ObservabilityPipelineQuotaProcessorOverflowAction, optional

        :param overrides: A list of alternate quota rules that apply to specific sets of events, identified by matching field values. Each override can define a custom limit.
        :type overrides: [ObservabilityPipelineQuotaProcessorOverride], optional

        :param partition_fields: A list of fields used to segment log traffic for quota enforcement. Quotas are tracked independently by unique combinations of these field values.
        :type partition_fields: [str], optional

        :param too_many_buckets_action: The action to take when the quota or bucket limit is exceeded. Options:
            - `drop`: Drop the event.
            - `no_action`: Let the event pass through.
            - `overflow_routing`: Route to an overflow destination.

            When `overflow_routing` is used, there must be a destination whose `inputs` reference this processor with the `<processor-id>.overflow_events` suffix to route the overflowing events. Only the following destination types support overflow inputs: `amazon_s3_generic`, `amazon_s3`, `google_cloud_storage`, and `azure_storage`.
        :type too_many_buckets_action: ObservabilityPipelineQuotaProcessorOverflowAction, optional

        :param group_by: A list of fields used to group log events for merging.
        :type group_by: [str]

        :param merge_strategies: List of merge strategies defining how values from grouped events should be combined.
        :type merge_strategies: [ObservabilityPipelineReduceProcessorMergeStrategy]

        :param action_when_missing_partitions: How to handle logs that are missing one of the `partition_fields`. Options:
            - `ignore`: Forward the event without applying spike protection.
            - `default_bucket`: Assign the event to a default partition.
        :type action_when_missing_partitions: ObservabilityPipelineSpikeProtectionProcessorActionWhenMissingPartitions, optional

        :param minimal_threshold: The minimum volume, in bytes, that must be observed within 24 hours before spike protection can activate. Defaults to 100 GiB.
        :type minimal_threshold: int, optional

        :param minimal_threshold_overrides: A list of per-partition overrides for the minimal threshold, identified by matching field values. Requires `partition_fields` to be set.
        :type minimal_threshold_overrides: [ObservabilityPipelineSpikeProtectionProcessorThresholdOverride], optional

        :param spike_action: The action to take with matching logs while spike protection is active. Options:
            - `drop`: Drop the event.
            - `no_action`: Let the event pass through.
            - `overflow_routing`: Route to an overflow destination.

            When `overflow_routing` is used, there must be a destination whose `inputs` reference this processor with the `<processor-id>.overflow_events` suffix to route the overflowing events.
        :type spike_action: ObservabilityPipelineSpikeProtectionProcessorSpikeAction

        :param spike_threshold: The number of standard deviations above the learned mean volume that must be exceeded before a spike is detected. Defaults to `5`.
        :type spike_threshold: float, optional

        :param arrays: A list of array split configurations.
        :type arrays: [ObservabilityPipelineSplitArrayProcessorArrayConfig]

        :param threshold: the number of events allowed in a given time window. Events sent after the threshold has been reached, are dropped.
        :type threshold: int

        :param window: The time window in seconds over which the threshold applies.
        :type window: float

        :param remaps: Array of VRL remap rules.
        :type remaps: [ObservabilityPipelineCustomProcessorRemap]

        :param enabled_metric_aggregation: [Recommended] Indicates whether generated metrics are automatically aggregated and enriched with the `worker_uuid` tag before being sent to the metric destination.
        :type enabled_metric_aggregation: bool, optional

        :param percentage: The percentage of events to sample.
        :type percentage: float

        :param tags: A list of static tags (key-value pairs) added to each metric processed by this component.
        :type tags: [ObservabilityPipelineFieldValue]

        :param aggregation_timing: Configures how metrics are assigned to aggregation windows. When omitted, metrics are grouped using system time.
        :type aggregation_timing: ObservabilityPipelineAggregateProcessorAggregationTiming, optional

        :param interval_secs: The interval, in seconds, over which metrics are aggregated.
        :type interval_secs: int

        :param limit_exceeded_action: The action to take when the cardinality limit is exceeded.
        :type limit_exceeded_action: ObservabilityPipelineTagCardinalityLimitProcessorAction

        :param per_metric_limits: A list of per-metric cardinality overrides that take precedence over the default `value_limit`.
        :type per_metric_limits: [ObservabilityPipelineTagCardinalityLimitProcessorPerMetricLimit], optional

        :param tracking_mode: Controls whether the processor uses exact or probabilistic tag tracking.
        :type tracking_mode: ObservabilityPipelineTagCardinalityLimitProcessorTrackingMode

        :param value_limit: The default maximum number of distinct tag value combinations allowed per metric.
        :type value_limit: int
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
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_filter_processor import (
            ObservabilityPipelineFilterProcessor,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_add_env_vars_processor import (
            ObservabilityPipelineAddEnvVarsProcessor,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_add_fields_processor import (
            ObservabilityPipelineAddFieldsProcessor,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_add_hostname_processor import (
            ObservabilityPipelineAddHostnameProcessor,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_datadog_tags_processor import (
            ObservabilityPipelineDatadogTagsProcessor,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_dedupe_processor import (
            ObservabilityPipelineDedupeProcessor,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_enrichment_table_processor import (
            ObservabilityPipelineEnrichmentTableProcessor,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_generate_metrics_processor import (
            ObservabilityPipelineGenerateMetricsProcessor,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_ocsf_mapper_processor import (
            ObservabilityPipelineOcsfMapperProcessor,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_parse_grok_processor import (
            ObservabilityPipelineParseGrokProcessor,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_parse_json_processor import (
            ObservabilityPipelineParseJSONProcessor,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_parse_xml_processor import (
            ObservabilityPipelineParseXMLProcessor,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_quota_processor import (
            ObservabilityPipelineQuotaProcessor,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_reduce_processor import (
            ObservabilityPipelineReduceProcessor,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_remove_fields_processor import (
            ObservabilityPipelineRemoveFieldsProcessor,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_rename_fields_processor import (
            ObservabilityPipelineRenameFieldsProcessor,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_spike_protection_processor import (
            ObservabilityPipelineSpikeProtectionProcessor,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_split_array_processor import (
            ObservabilityPipelineSplitArrayProcessor,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_throttle_processor import (
            ObservabilityPipelineThrottleProcessor,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_custom_processor import (
            ObservabilityPipelineCustomProcessor,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_generate_metrics_v2_processor import (
            ObservabilityPipelineGenerateMetricsV2Processor,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_sample_processor import (
            ObservabilityPipelineSampleProcessor,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_sensitive_data_scanner_processor import (
            ObservabilityPipelineSensitiveDataScannerProcessor,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_add_metric_tags_processor import (
            ObservabilityPipelineAddMetricTagsProcessor,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_aggregate_processor import (
            ObservabilityPipelineAggregateProcessor,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_metric_enrichment_table_processor import (
            ObservabilityPipelineMetricEnrichmentTableProcessor,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_metric_tags_processor import (
            ObservabilityPipelineMetricTagsProcessor,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_rename_metric_tags_processor import (
            ObservabilityPipelineRenameMetricTagsProcessor,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_tag_cardinality_limit_processor import (
            ObservabilityPipelineTagCardinalityLimitProcessor,
        )

        return {
            "oneOf": [
                ObservabilityPipelineFilterProcessor,
                ObservabilityPipelineAddEnvVarsProcessor,
                ObservabilityPipelineAddFieldsProcessor,
                ObservabilityPipelineAddHostnameProcessor,
                ObservabilityPipelineDatadogTagsProcessor,
                ObservabilityPipelineDedupeProcessor,
                ObservabilityPipelineEnrichmentTableProcessor,
                ObservabilityPipelineGenerateMetricsProcessor,
                ObservabilityPipelineOcsfMapperProcessor,
                ObservabilityPipelineParseGrokProcessor,
                ObservabilityPipelineParseJSONProcessor,
                ObservabilityPipelineParseXMLProcessor,
                ObservabilityPipelineQuotaProcessor,
                ObservabilityPipelineReduceProcessor,
                ObservabilityPipelineRemoveFieldsProcessor,
                ObservabilityPipelineRenameFieldsProcessor,
                ObservabilityPipelineSpikeProtectionProcessor,
                ObservabilityPipelineSplitArrayProcessor,
                ObservabilityPipelineThrottleProcessor,
                ObservabilityPipelineCustomProcessor,
                ObservabilityPipelineGenerateMetricsV2Processor,
                ObservabilityPipelineSampleProcessor,
                ObservabilityPipelineSensitiveDataScannerProcessor,
                ObservabilityPipelineAddMetricTagsProcessor,
                ObservabilityPipelineAggregateProcessor,
                ObservabilityPipelineMetricEnrichmentTableProcessor,
                ObservabilityPipelineMetricTagsProcessor,
                ObservabilityPipelineRenameMetricTagsProcessor,
                ObservabilityPipelineTagCardinalityLimitProcessor,
            ],
        }
