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
    from datadog_api_client_security_findings.v2.model.scanned_asset_metadata import ScannedAssetMetadata
    from datadog_api_client_security_findings.v2.model.links import Links
    from datadog_api_client_security_findings.v2.model.metadata import Metadata


class ScannedAssetsMetadata(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_findings.v2.model.scanned_asset_metadata import ScannedAssetMetadata
        from datadog_api_client_security_findings.v2.model.links import Links
        from datadog_api_client_security_findings.v2.model.metadata import Metadata

        return {
            "data": ([ScannedAssetMetadata],),
            "links": (Links,),
            "meta": (Metadata,),
        }

    attribute_map = {
        "data": "data",
        "links": "links",
        "meta": "meta",
    }

    def __init__(
        self_,
        data: List[ScannedAssetMetadata],
        links: Union[Links, UnsetType] = unset,
        meta: Union[Metadata, UnsetType] = unset,
        **kwargs,
    ):
        """
        The expected response schema when listing scanned assets metadata.

        :param data: List of scanned assets metadata.
        :type data: [ScannedAssetMetadata]

        :param links: The JSON:API links related to pagination.
        :type links: Links, optional

        :param meta: The metadata related to this request.
        :type meta: Metadata, optional
        """
        if links is not unset:
            kwargs["links"] = links
        if meta is not unset:
            kwargs["meta"] = meta
        super().__init__(kwargs)

        self_.data = data
