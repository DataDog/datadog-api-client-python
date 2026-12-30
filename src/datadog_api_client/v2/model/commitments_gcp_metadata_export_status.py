# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.commitments_gcp_metadata_export_state import CommitmentsGcpMetadataExportState


class CommitmentsGcpMetadataExportStatus(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.commitments_gcp_metadata_export_state import CommitmentsGcpMetadataExportState

        return {
            "billing_account_id": (str,),
            "error_codes": ([int],),
            "status": (CommitmentsGcpMetadataExportState,),
        }

    attribute_map = {
        "billing_account_id": "billing_account_id",
        "error_codes": "error_codes",
        "status": "status",
    }

    def __init__(
        self_,
        billing_account_id: str,
        status: CommitmentsGcpMetadataExportState,
        error_codes: Union[List[int], UnsetType] = unset,
        **kwargs,
    ):
        """
        Health of the committed use discount metadata export of a GCP billing account.

        :param billing_account_id: The GCP billing account ID.
        :type billing_account_id: str

        :param error_codes: Error codes reported for the metadata export. Omitted when there are none.
        :type error_codes: [int], optional

        :param status: State of the committed use discount metadata export of a GCP billing account.
        :type status: CommitmentsGcpMetadataExportState
        """
        if error_codes is not unset:
            kwargs["error_codes"] = error_codes
        super().__init__(kwargs)

        self_.billing_account_id = billing_account_id
        self_.status = status
