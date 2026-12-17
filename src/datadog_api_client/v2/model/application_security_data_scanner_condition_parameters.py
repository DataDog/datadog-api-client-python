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
    from datadog_api_client.v2.model.application_security_data_scanner_condition_options import (
        ApplicationSecurityDataScannerConditionOptions,
    )


class ApplicationSecurityDataScannerConditionParameters(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.application_security_data_scanner_condition_options import (
            ApplicationSecurityDataScannerConditionOptions,
        )

        return {
            "list": ([str],),
            "options": (ApplicationSecurityDataScannerConditionOptions,),
            "regex": (str,),
        }

    attribute_map = {
        "list": "list",
        "options": "options",
        "regex": "regex",
    }

    def __init__(
        self_,
        list: Union[List[str], UnsetType] = unset,
        options: Union[ApplicationSecurityDataScannerConditionOptions, UnsetType] = unset,
        regex: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The parameters of an API data scanner condition. ``regex`` is required by the ``match_regex``
        and ``match_regex_with_checksum`` operators, and ``list`` by the ``phrase_match`` and ``exact_match`` operators.

        :param list: The strings used by the ``phrase_match`` and ``exact_match`` operators.
        :type list: [str], optional

        :param options: Options of an API data scanner condition.
        :type options: ApplicationSecurityDataScannerConditionOptions, optional

        :param regex: The regular expression used by the ``match_regex`` and ``match_regex_with_checksum`` operators.
        :type regex: str, optional
        """
        if list is not unset:
            kwargs["list"] = list
        if options is not unset:
            kwargs["options"] = options
        if regex is not unset:
            kwargs["regex"] = regex
        super().__init__(kwargs)
