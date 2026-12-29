# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.commitments_unit import CommitmentsUnit
    from datadog_api_client.v2.model.commitments_gcp_metadata_export_status import CommitmentsGcpMetadataExportStatus


class CommitmentsListMeta(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.commitments_unit import CommitmentsUnit
        from datadog_api_client.v2.model.commitments_gcp_metadata_export_status import (
            CommitmentsGcpMetadataExportStatus,
        )

        return {
            "committed_spend_unit": (CommitmentsUnit,),
            "cost_unit": (CommitmentsUnit,),
            "metadata_exports": ([CommitmentsGcpMetadataExportStatus],),
            "unused_cost_unavailable": (bool,),
        }

    attribute_map = {
        "committed_spend_unit": "committed_spend_unit",
        "cost_unit": "cost_unit",
        "metadata_exports": "metadata_exports",
        "unused_cost_unavailable": "unused_cost_unavailable",
    }

    def __init__(
        self_,
        committed_spend_unit: Union[CommitmentsUnit, none_type, UnsetType] = unset,
        cost_unit: Union[CommitmentsUnit, none_type, UnsetType] = unset,
        metadata_exports: Union[List[CommitmentsGcpMetadataExportStatus], UnsetType] = unset,
        unused_cost_unavailable: Union[bool, UnsetType] = unset,
        **kwargs,
    ):
        """
        Metadata for a commitments list response.

        :param committed_spend_unit: Unit metadata for a numeric metric. Unset fields are omitted, and the unit is ``null`` when it is unknown.
        :type committed_spend_unit: CommitmentsUnit, none_type, optional

        :param cost_unit: Unit metadata for a numeric metric. Unset fields are omitted, and the unit is ``null`` when it is unknown.
        :type cost_unit: CommitmentsUnit, none_type, optional

        :param metadata_exports: Metadata export health of each GCP billing account tied to the returned commitments.
        :type metadata_exports: [CommitmentsGcpMetadataExportStatus], optional

        :param unused_cost_unavailable: Whether Azure cost data lacks the unused cost of some commitments, for example when an export is
            scoped below the billing profile. When ``true`` , utilization is overstated.
        :type unused_cost_unavailable: bool, optional
        """
        if committed_spend_unit is not unset:
            kwargs["committed_spend_unit"] = committed_spend_unit
        if cost_unit is not unset:
            kwargs["cost_unit"] = cost_unit
        if metadata_exports is not unset:
            kwargs["metadata_exports"] = metadata_exports
        if unused_cost_unavailable is not unset:
            kwargs["unused_cost_unavailable"] = unused_cost_unavailable
        super().__init__(kwargs)
