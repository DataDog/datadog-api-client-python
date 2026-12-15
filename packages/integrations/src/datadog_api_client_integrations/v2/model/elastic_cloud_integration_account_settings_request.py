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


class ElasticCloudIntegrationAccountSettingsRequest(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        return {
            "tags": (str,),
            "url": (str,),
        }

    attribute_map = {
        "tags": "tags",
        "url": "url",
    }

    def __init__(self_, url: str, tags: Union[str, UnsetType] = unset, **kwargs):
        """
        Settings for creating the Elastic Cloud integration account.

        :param tags: Comma-separated list of custom tags for this Elastic Cloud deployment.
        :type tags: str, optional

        :param url: Elastic Cloud deployment URL.
        :type url: str
        """
        if tags is not unset:
            kwargs["tags"] = tags
        super().__init__(kwargs)

        self_.url = url
