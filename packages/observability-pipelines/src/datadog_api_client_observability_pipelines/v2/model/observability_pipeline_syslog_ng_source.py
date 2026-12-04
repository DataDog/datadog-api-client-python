# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_syslog_source_mode import (
        ObservabilityPipelineSyslogSourceMode,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_mtls_server_tls import (
        ObservabilityPipelineMtlsServerTls,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_syslog_ng_source_type import (
        ObservabilityPipelineSyslogNgSourceType,
    )


class ObservabilityPipelineSyslogNgSource(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_syslog_source_mode import (
            ObservabilityPipelineSyslogSourceMode,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_mtls_server_tls import (
            ObservabilityPipelineMtlsServerTls,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_syslog_ng_source_type import (
            ObservabilityPipelineSyslogNgSourceType,
        )

        return {
            "address_key": (str,),
            "id": (str,),
            "mode": (ObservabilityPipelineSyslogSourceMode,),
            "tls": (ObservabilityPipelineMtlsServerTls,),
            "type": (ObservabilityPipelineSyslogNgSourceType,),
        }

    attribute_map = {
        "address_key": "address_key",
        "id": "id",
        "mode": "mode",
        "tls": "tls",
        "type": "type",
    }

    def __init__(
        self_,
        id: str,
        mode: ObservabilityPipelineSyslogSourceMode,
        type: ObservabilityPipelineSyslogNgSourceType,
        address_key: Union[str, UnsetType] = unset,
        tls: Union[ObservabilityPipelineMtlsServerTls, UnsetType] = unset,
        **kwargs,
    ):
        """
        The ``syslog_ng`` source listens for logs over TCP or UDP from a ``syslog-ng`` server using the syslog protocol.

        **Supported pipeline types:** logs

        :param address_key: Name of the environment variable or secret that holds the listen address for the syslog-ng receiver.
        :type address_key: str, optional

        :param id: The unique identifier for this component. Used in other parts of the pipeline to reference this component (for example, as the ``input`` to downstream components).
        :type id: str

        :param mode: Protocol used by the syslog source to receive messages.
        :type mode: ObservabilityPipelineSyslogSourceMode

        :param tls: Configuration for enabling TLS encryption between the pipeline component and external connecting clients.
        :type tls: ObservabilityPipelineMtlsServerTls, optional

        :param type: The source type. The value should always be ``syslog_ng``.
        :type type: ObservabilityPipelineSyslogNgSourceType
        """
        if address_key is not unset:
            kwargs["address_key"] = address_key
        if tls is not unset:
            kwargs["tls"] = tls
        super().__init__(kwargs)

        self_.id = id
        self_.mode = mode
        self_.type = type
