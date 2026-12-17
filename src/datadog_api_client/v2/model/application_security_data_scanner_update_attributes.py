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


class ApplicationSecurityDataScannerUpdateAttributes(ModelNormal):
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
            "is_enabled": (bool,),
            "key": (ApplicationSecurityDataScannerCondition,),
            "name": (str,),
            "tags": (ApplicationSecurityDataScannerTags,),
            "value": (ApplicationSecurityDataScannerCondition,),
        }

    attribute_map = {
        "description": "description",
        "is_enabled": "is_enabled",
        "key": "key",
        "name": "name",
        "tags": "tags",
        "value": "value",
    }

    def __init__(
        self_,
        is_enabled: bool,
        description: Union[str, UnsetType] = unset,
        key: Union[ApplicationSecurityDataScannerCondition, UnsetType] = unset,
        name: Union[str, UnsetType] = unset,
        tags: Union[ApplicationSecurityDataScannerTags, UnsetType] = unset,
        value: Union[ApplicationSecurityDataScannerCondition, UnsetType] = unset,
        **kwargs,
    ):
        """
        The attributes of the API data scanner, replacing the current ones. For a custom scanner, every attribute is
        replaced: ``name`` , ``tags`` and at least one of ``key`` or ``value`` are required. For a Datadog default scanner, only
        ``is_enabled`` is applied and the other attributes are ignored.

        :param description: The description of the API data scanner.
        :type description: str, optional

        :param is_enabled: Whether the scanner runs. ``true`` means the scanner runs, ``false`` means it does not.
        :type is_enabled: bool

        :param key: A condition matched by an API data scanner.
        :type key: ApplicationSecurityDataScannerCondition, optional

        :param name: The name of the API data scanner. Required for a custom scanner.
        :type name: str, optional

        :param tags: The tags of the API data scanner. ``category`` and ``type`` are required; other tags are kept as given.
        :type tags: ApplicationSecurityDataScannerTags, optional

        :param value: A condition matched by an API data scanner.
        :type value: ApplicationSecurityDataScannerCondition, optional
        """
        if description is not unset:
            kwargs["description"] = description
        if key is not unset:
            kwargs["key"] = key
        if name is not unset:
            kwargs["name"] = name
        if tags is not unset:
            kwargs["tags"] = tags
        if value is not unset:
            kwargs["value"] = value
        super().__init__(kwargs)

        self_.is_enabled = is_enabled
