# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.application_security_data_scanner_condition import (
        ApplicationSecurityDataScannerCondition,
    )
    from datadog_api_client.v2.model.application_security_data_scanner_tags import ApplicationSecurityDataScannerTags


class ApplicationSecurityDataScannerCreateAttributes(ModelNormal):
    validations = {
        "description": {
            "max_length": 1024,
        },
        "name": {
            "max_length": 255,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.application_security_data_scanner_condition import (
            ApplicationSecurityDataScannerCondition,
        )
        from datadog_api_client.v2.model.application_security_data_scanner_tags import (
            ApplicationSecurityDataScannerTags,
        )

        return {
            "description": (str,),
            "key": (ApplicationSecurityDataScannerCondition,),
            "name": (str,),
            "tags": (ApplicationSecurityDataScannerTags,),
            "value": (ApplicationSecurityDataScannerCondition,),
        }

    attribute_map = {
        "description": "description",
        "key": "key",
        "name": "name",
        "tags": "tags",
        "value": "value",
    }

    def __init__(
        self_,
        name: str,
        tags: ApplicationSecurityDataScannerTags,
        description: Union[str, UnsetType] = unset,
        key: Union[ApplicationSecurityDataScannerCondition, UnsetType] = unset,
        value: Union[ApplicationSecurityDataScannerCondition, UnsetType] = unset,
        **kwargs,
    ):
        """
        The attributes of a new custom API data scanner. At least one of ``key`` or ``value`` is required.
        New scanners start enabled.

        :param description: The description of the API data scanner.
        :type description: str, optional

        :param key: A condition matched by an API data scanner.
        :type key: ApplicationSecurityDataScannerCondition, optional

        :param name: The name of the API data scanner.
        :type name: str

        :param tags: The tags of the API data scanner. ``category`` and ``type`` are required; other tags are kept as given.
        :type tags: ApplicationSecurityDataScannerTags

        :param value: A condition matched by an API data scanner.
        :type value: ApplicationSecurityDataScannerCondition, optional
        """
        if description is not unset:
            kwargs["description"] = description
        if key is not unset:
            kwargs["key"] = key
        if value is not unset:
            kwargs["value"] = value
        super().__init__(kwargs)

        self_.name = name
        self_.tags = tags
