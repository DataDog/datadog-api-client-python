# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class GCPCudMetadataConfigPatch(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "dataset_id": (str,),
            "project_id": (str,),
            "table_id": (str,),
        }

    attribute_map = {
        "dataset_id": "dataset_id",
        "project_id": "project_id",
        "table_id": "table_id",
    }

    def __init__(
        self_,
        dataset_id: Union[str, UnsetType] = unset,
        project_id: Union[str, UnsetType] = unset,
        table_id: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The BigQuery table that holds the Google Cloud committed use discount (CUD) metadata export. Send ``project_id`` , ``dataset_id`` , and ``table_id`` to set the export, or an empty object to turn it off.

        :param dataset_id: The BigQuery dataset ID of the CUD metadata export.
        :type dataset_id: str, optional

        :param project_id: The Google Cloud project ID of the CUD metadata export.
        :type project_id: str, optional

        :param table_id: The BigQuery table ID of the CUD metadata export. Google names this table, so it is always ``cud_subscriptions_export``.
        :type table_id: str, optional
        """
        if dataset_id is not unset:
            kwargs["dataset_id"] = dataset_id
        if project_id is not unset:
            kwargs["project_id"] = project_id
        if table_id is not unset:
            kwargs["table_id"] = table_id
        super().__init__(kwargs)
