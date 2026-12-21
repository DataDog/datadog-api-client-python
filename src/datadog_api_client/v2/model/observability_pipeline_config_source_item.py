# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class ObservabilityPipelineConfigSourceItem(ModelComposed):
    def __init__(self, **kwargs):
        """
        A data source for the pipeline.

        :param address_key: Name of the environment variable or secret that holds the listen address for the Datadog Agent source.
        :type address_key: str, optional

        :param id: The unique identifier for this component. Used in other parts of the pipeline to reference this component (for example, as the `input` to downstream components).
        :type id: str

        :param tls: Configuration for enabling TLS encryption between the pipeline component and external services.
        :type tls: ObservabilityPipelineTls, optional

        :param type: The source type. The value should always be `datadog_agent`.
        :type type: ObservabilityPipelineDatadogAgentSourceType

        :param grpc_address_key: Environment variable name containing the gRPC server address for receiving OTLP data. Must be a valid environment variable name (alphanumeric characters and underscores only).
        :type grpc_address_key: str, optional

        :param http: Settings for the HTTP listener of the `opentelemetry` source. Only supported in logs pipelines;
            does not apply to OTLP over gRPC. Requires Observability Pipelines Worker 2.27.0 or later.
        :type http: ObservabilityPipelineOpentelemetrySourceHttp, optional

        :param http_address_key: Environment variable name containing the HTTP server address for receiving OTLP data. Must be a valid environment variable name (alphanumeric characters and underscores only).
        :type http_address_key: str, optional

        :param auth: AWS authentication credentials used for accessing AWS services such as S3.
            If omitted, the system’s default credentials are used (for example, the IAM role and environment variables).
        :type auth: ObservabilityPipelineAwsAuth, optional

        :param compression: Compression format for objects retrieved from the S3 bucket. Use `auto` to detect compression from the object's Content-Encoding header or file extension.
        :type compression: ObservabilityPipelineAmazonS3SourceCompression, optional

        :param region: AWS region where the S3 bucket resides.
        :type region: str

        :param url_key: Name of the environment variable or secret that holds the S3 bucket URL.
        :type url_key: str, optional

        :param access_key_id_key: Name of the environment variable or secret that holds the AWS access key ID that CrowdStrike generated for the FDR feed.
        :type access_key_id_key: str, optional

        :param client_concurrency: Number of concurrent tasks polling the SQS queue. Defaults to the number of Worker threads.
        :type client_concurrency: int, optional

        :param max_number_of_messages: Maximum number of SQS messages to receive per poll. Each message can reference multiple files. Defaults to 1.
        :type max_number_of_messages: int, optional

        :param secret_access_key_key: Name of the environment variable or secret that holds the AWS secret access key that CrowdStrike generated for the FDR feed.
        :type secret_access_key_key: str, optional

        :param visibility_timeout_secs: Number of seconds a received SQS message is hidden from other consumers. Set it higher than the time needed to download and process the largest FDR file. `0` makes a message visible to other consumers right away, which can cause duplicate logs. Defaults to `600` (10 minutes) for Worker version 2.27.0 and later, and `300` (5 minutes) for earlier supported versions.
        :type visibility_timeout_secs: int, optional

        :param engine: The database to connect to.
        :type engine: ObservabilityPipelineDatabaseSourceEngine

        :param max_connections: Size of the connection pool shared by all queries. Defaults to the number of queries, up to 50. Requires Worker version 2.27 or later.
        :type max_connections: int, optional

        :param queries: The queries to run. Query names must be unique within the source. More than one query requires Worker version 2.27 or later.
        :type queries: [ObservabilityPipelineDatabaseSourceQuery]

        :param decoding: The decoding format used to interpret incoming logs.
        :type decoding: ObservabilityPipelineDecoding

        :param project: The Google Cloud project ID that owns the Pub/Sub subscription.
        :type project: str

        :param subscription: The Pub/Sub subscription name from which messages are consumed.
        :type subscription: str

        :param auth_strategy: Optional authentication strategy for HTTP requests.
        :type auth_strategy: ObservabilityPipelineHttpClientSourceAuthStrategy, optional

        :param custom_key: Name of the environment variable or secret that holds a custom header value (used with custom auth strategies).
        :type custom_key: str, optional

        :param endpoint_url_key: Name of the environment variable or secret that holds the HTTP endpoint URL to scrape.
        :type endpoint_url_key: str, optional

        :param password_key: Name of the environment variable or secret that holds the password (used when `auth_strategy` is `basic`).
        :type password_key: str, optional

        :param scrape_interval_secs: The interval (in seconds) between HTTP scrape requests.
        :type scrape_interval_secs: int, optional

        :param scrape_timeout_secs: The timeout (in seconds) for each scrape request.
        :type scrape_timeout_secs: int, optional

        :param token_key: Name of the environment variable or secret that holds the bearer token (used when `auth_strategy` is `bearer`).
        :type token_key: str, optional

        :param username_key: Name of the environment variable or secret that holds the username (used when `auth_strategy` is `basic`).
        :type username_key: str, optional

        :param headers: Exact HTTP request header names whose values are copied onto each log event, as top-level fields
            named after the header. Names are matched case-insensitively. A field that already exists on the
            event is kept, and a header missing from the request sets its field to `null`.

            Header values become event data: they are sent to downstream destinations and appear in Live
            Capture samples. Credential headers, such as `Authorization` and the source's own token headers,
            are rejected.
        :type headers: [str], optional

        :param valid_tokens: A list of tokens that are accepted for authenticating incoming HTTP requests. When set,
            the source rejects any request whose token does not match an enabled entry in this list.
            Cannot be combined with the `plain` auth strategy.
        :type valid_tokens: [ObservabilityPipelineHttpServerSourceValidToken], optional

        :param bootstrap_servers_key: Name of the environment variable or secret that holds the Kafka bootstrap servers list.
        :type bootstrap_servers_key: str, optional

        :param group_id: Consumer group ID used by the Kafka client.
        :type group_id: str

        :param librdkafka_options: Optional list of advanced Kafka client configuration options, defined as key-value pairs.
        :type librdkafka_options: [ObservabilityPipelineKafkaLibrdkafkaOption], optional

        :param sasl: Specifies the SASL mechanism for authenticating with a Kafka cluster.
        :type sasl: ObservabilityPipelineKafkaSasl, optional

        :param topics: A list of Kafka topic names to subscribe to. The source ingests messages from each topic specified.
        :type topics: [str]

        :param mode: Protocol used by the syslog source to receive messages.
        :type mode: ObservabilityPipelineSyslogSourceMode

        :param framing: Framing method configuration for the socket source.
        :type framing: ObservabilityPipelineSocketSourceFraming

        :param store_hec_token: When `true`, the Splunk HEC token from the incoming request is stored in the event metadata.
            This allows downstream components to forward the token to other Splunk HEC destinations.
        :type store_hec_token: bool, optional

        :param max_connection_duration_secs: Maximum duration, in seconds, that a connection can remain open before it is closed. When unset, connections can remain open indefinitely. With `tls.client_identity` set, it defaults to 300 seconds instead and must be between 30 and 86400 seconds.
        :type max_connection_duration_secs: int, optional

        :param uri_key: Name of the environment variable or secret that holds the WebSocket server URI (`ws://` or `wss://`).
        :type uri_key: str, optional

        :param path: The HTTP path on which the source listens for incoming Prometheus Remote Write requests.
        :type path: str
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
        from datadog_api_client.v2.model.observability_pipeline_datadog_agent_source import (
            ObservabilityPipelineDatadogAgentSource,
        )
        from datadog_api_client.v2.model.observability_pipeline_opentelemetry_source import (
            ObservabilityPipelineOpentelemetrySource,
        )
        from datadog_api_client.v2.model.observability_pipeline_amazon_data_firehose_source import (
            ObservabilityPipelineAmazonDataFirehoseSource,
        )
        from datadog_api_client.v2.model.observability_pipeline_amazon_s3_source import (
            ObservabilityPipelineAmazonS3Source,
        )
        from datadog_api_client.v2.model.observability_pipeline_crowd_strike_fdr_source import (
            ObservabilityPipelineCrowdStrikeFdrSource,
        )
        from datadog_api_client.v2.model.observability_pipeline_database_source import (
            ObservabilityPipelineDatabaseSource,
        )
        from datadog_api_client.v2.model.observability_pipeline_fluent_bit_source import (
            ObservabilityPipelineFluentBitSource,
        )
        from datadog_api_client.v2.model.observability_pipeline_fluentd_source import ObservabilityPipelineFluentdSource
        from datadog_api_client.v2.model.observability_pipeline_google_pub_sub_source import (
            ObservabilityPipelineGooglePubSubSource,
        )
        from datadog_api_client.v2.model.observability_pipeline_http_client_source import (
            ObservabilityPipelineHttpClientSource,
        )
        from datadog_api_client.v2.model.observability_pipeline_http_server_source import (
            ObservabilityPipelineHttpServerSource,
        )
        from datadog_api_client.v2.model.observability_pipeline_kafka_source import ObservabilityPipelineKafkaSource
        from datadog_api_client.v2.model.observability_pipeline_logstash_source import (
            ObservabilityPipelineLogstashSource,
        )
        from datadog_api_client.v2.model.observability_pipeline_rsyslog_source import ObservabilityPipelineRsyslogSource
        from datadog_api_client.v2.model.observability_pipeline_socket_source import ObservabilityPipelineSocketSource
        from datadog_api_client.v2.model.observability_pipeline_splunk_hec_source import (
            ObservabilityPipelineSplunkHecSource,
        )
        from datadog_api_client.v2.model.observability_pipeline_splunk_tcp_source import (
            ObservabilityPipelineSplunkTcpSource,
        )
        from datadog_api_client.v2.model.observability_pipeline_sumo_logic_source import (
            ObservabilityPipelineSumoLogicSource,
        )
        from datadog_api_client.v2.model.observability_pipeline_syslog_ng_source import (
            ObservabilityPipelineSyslogNgSource,
        )
        from datadog_api_client.v2.model.observability_pipeline_websocket_source import (
            ObservabilityPipelineWebsocketSource,
        )
        from datadog_api_client.v2.model.observability_pipeline_prometheus_remote_write_source import (
            ObservabilityPipelinePrometheusRemoteWriteSource,
        )

        return {
            "oneOf": [
                ObservabilityPipelineDatadogAgentSource,
                ObservabilityPipelineOpentelemetrySource,
                ObservabilityPipelineAmazonDataFirehoseSource,
                ObservabilityPipelineAmazonS3Source,
                ObservabilityPipelineCrowdStrikeFdrSource,
                ObservabilityPipelineDatabaseSource,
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
            ],
        }
