# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_logs.v2.model.logs_archive_attributes_compression_method import (
        LogsArchiveAttributesCompressionMethod,
    )
    from datadog_api_client_logs.v2.model.logs_archive_destination import LogsArchiveDestination
    from datadog_api_client_logs.v2.model.logs_archive_state import LogsArchiveState
    from datadog_api_client_logs.v2.model.logs_archive_destination_azure import LogsArchiveDestinationAzure
    from datadog_api_client_logs.v2.model.logs_archive_destination_gcs import LogsArchiveDestinationGCS
    from datadog_api_client_logs.v2.model.logs_archive_destination_s3 import LogsArchiveDestinationS3


class LogsArchiveAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_logs.v2.model.logs_archive_attributes_compression_method import (
            LogsArchiveAttributesCompressionMethod,
        )
        from datadog_api_client_logs.v2.model.logs_archive_destination import LogsArchiveDestination
        from datadog_api_client_logs.v2.model.logs_archive_state import LogsArchiveState

        return {
            "compression_method": (LogsArchiveAttributesCompressionMethod,),
            "destination": (LogsArchiveDestination,),
            "include_tags": (bool,),
            "lookup_attributes": ([str],),
            "name": (str,),
            "partitioning_attributes": ([str],),
            "query": (str,),
            "rehydration_max_scan_size_in_gb": (int, none_type),
            "rehydration_tags": ([str],),
            "state": (LogsArchiveState,),
        }

    attribute_map = {
        "compression_method": "compression_method",
        "destination": "destination",
        "include_tags": "include_tags",
        "lookup_attributes": "lookup_attributes",
        "name": "name",
        "partitioning_attributes": "partitioning_attributes",
        "query": "query",
        "rehydration_max_scan_size_in_gb": "rehydration_max_scan_size_in_gb",
        "rehydration_tags": "rehydration_tags",
        "state": "state",
    }

    def __init__(
        self_,
        destination: Union[
            Union[
                LogsArchiveDestination, LogsArchiveDestinationAzure, LogsArchiveDestinationGCS, LogsArchiveDestinationS3
            ],
            none_type,
        ],
        name: str,
        query: str,
        compression_method: Union[LogsArchiveAttributesCompressionMethod, UnsetType] = unset,
        include_tags: Union[bool, UnsetType] = unset,
        lookup_attributes: Union[List[str], UnsetType] = unset,
        partitioning_attributes: Union[List[str], UnsetType] = unset,
        rehydration_max_scan_size_in_gb: Union[int, none_type, UnsetType] = unset,
        rehydration_tags: Union[List[str], UnsetType] = unset,
        state: Union[LogsArchiveState, UnsetType] = unset,
        **kwargs,
    ):
        """
        The attributes associated with the archive.

        :param compression_method: The type of compression for the archive.
        :type compression_method: LogsArchiveAttributesCompressionMethod, optional

        :param destination: An archive's destination.
        :type destination: LogsArchiveDestination, none_type

        :param include_tags: To store the tags in the archive, set the value "true".
            If it is set to "false", the tags will be deleted when the logs are sent to the archive.
        :type include_tags: bool, optional

        :param lookup_attributes: An array of attributes to use as lookup keys for the archive.
        :type lookup_attributes: [str], optional

        :param name: The archive name.
        :type name: str

        :param partitioning_attributes: An array of attributes to use as partition keys for the archive. The attribute used most frequently for querying should be first.
        :type partitioning_attributes: [str], optional

        :param query: The archive query/filter. Logs matching this query are included in the archive.
        :type query: str

        :param rehydration_max_scan_size_in_gb: Maximum scan size for rehydration from this archive.
        :type rehydration_max_scan_size_in_gb: int, none_type, optional

        :param rehydration_tags: An array of tags to add to rehydrated logs from an archive.
        :type rehydration_tags: [str], optional

        :param state: The state of the archive.
        :type state: LogsArchiveState, optional
        """
        if compression_method is not unset:
            kwargs["compression_method"] = compression_method
        if include_tags is not unset:
            kwargs["include_tags"] = include_tags
        if lookup_attributes is not unset:
            kwargs["lookup_attributes"] = lookup_attributes
        if partitioning_attributes is not unset:
            kwargs["partitioning_attributes"] = partitioning_attributes
        if rehydration_max_scan_size_in_gb is not unset:
            kwargs["rehydration_max_scan_size_in_gb"] = rehydration_max_scan_size_in_gb
        if rehydration_tags is not unset:
            kwargs["rehydration_tags"] = rehydration_tags
        if state is not unset:
            kwargs["state"] = state
        super().__init__(kwargs)

        self_.destination = destination
        self_.name = name
        self_.query = query
