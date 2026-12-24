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
    from datadog_api_client.v2.model.logs_warning import LogsWarning


class LogsPatternsQueryMeta(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.logs_warning import LogsWarning

        return {
            "elapsed": (int,),
            "warnings": ([LogsWarning],),
        }

    attribute_map = {
        "elapsed": "elapsed",
        "warnings": "warnings",
    }

    def __init__(
        self_, elapsed: Union[int, UnsetType] = unset, warnings: Union[List[LogsWarning], UnsetType] = unset, **kwargs
    ):
        """
        Metadata about the query execution.

        :param elapsed: Time spent running the query, in milliseconds.
        :type elapsed: int, optional

        :param warnings: Warnings raised while running the query.
        :type warnings: [LogsWarning], optional
        """
        if elapsed is not unset:
            kwargs["elapsed"] = elapsed
        if warnings is not unset:
            kwargs["warnings"] = warnings
        super().__init__(kwargs)
