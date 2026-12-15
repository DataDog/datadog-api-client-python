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
    from datadog_api_client_sensitive_data_scanner.v2.model.sensitive_data_scanner_group_management_mode import (
        SensitiveDataScannerGroupManagementMode,
    )
    from datadog_api_client_sensitive_data_scanner.v2.model.sensitive_data_scanner_group_target import (
        SensitiveDataScannerGroupTarget,
    )


class SensitiveDataScannerTargetGroupAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_sensitive_data_scanner.v2.model.sensitive_data_scanner_group_management_mode import (
            SensitiveDataScannerGroupManagementMode,
        )
        from datadog_api_client_sensitive_data_scanner.v2.model.sensitive_data_scanner_group_target import (
            SensitiveDataScannerGroupTarget,
        )

        return {
            "description": (str,),
            "is_enabled": (bool,),
            "management_mode": (SensitiveDataScannerGroupManagementMode,),
            "name": (str,),
            "subscribed_rule_labels": ([str],),
            "targets": ([SensitiveDataScannerGroupTarget],),
        }

    attribute_map = {
        "description": "description",
        "is_enabled": "is_enabled",
        "management_mode": "management_mode",
        "name": "name",
        "subscribed_rule_labels": "subscribed_rule_labels",
        "targets": "targets",
    }

    def __init__(
        self_,
        description: str,
        is_enabled: bool,
        name: str,
        targets: List[SensitiveDataScannerGroupTarget],
        management_mode: Union[SensitiveDataScannerGroupManagementMode, UnsetType] = unset,
        subscribed_rule_labels: Union[List[str], UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of a scanning group of a target.

        :param description: Description of the group.
        :type description: str

        :param is_enabled: Whether or not the group is enabled.
        :type is_enabled: bool

        :param management_mode: How the rules of the scanning group are managed. A ``managed`` group includes every library rule
            with one of its subscribed rule labels. A ``user`` group only includes the rules added to it.
        :type management_mode: SensitiveDataScannerGroupManagementMode, optional

        :param name: Name of the group.
        :type name: str

        :param subscribed_rule_labels: Labels of the library rules included in a managed group. Empty for a user group.
        :type subscribed_rule_labels: [str], optional

        :param targets: Targets the scanning group applies to. A scanning group has a single target for now.
        :type targets: [SensitiveDataScannerGroupTarget]
        """
        if management_mode is not unset:
            kwargs["management_mode"] = management_mode
        if subscribed_rule_labels is not unset:
            kwargs["subscribed_rule_labels"] = subscribed_rule_labels
        super().__init__(kwargs)

        self_.description = description
        self_.is_enabled = is_enabled
        self_.name = name
        self_.targets = targets
