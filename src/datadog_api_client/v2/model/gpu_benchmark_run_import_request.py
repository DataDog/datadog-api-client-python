# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    file_type,
    unset,
    UnsetType,
)


class GpuBenchmarkRunImportRequest(ModelNormal):
    validations = {
        "utc_offset": {},
    }

    @cached_property
    def openapi_types(_):
        return {
            "file": (file_type,),
            "utc_offset": (str,),
        }

    attribute_map = {
        "file": "file",
        "utc_offset": "utc_offset",
    }

    def __init__(self_, file: Union[file_type, UnsetType] = unset, utc_offset: Union[str, UnsetType] = unset, **kwargs):
        """
        The multipart body of a run import.

        :param file: The run's AIPerf summary file, ``profile_export_aiperf.json`` , from AIPerf 0.13 or later. Required.
        :type file: file_type, optional

        :param utc_offset: The UTC offset of the file's ``start_time`` and ``end_time`` when they have none, from ``-12:00`` to
            ``+14:00``. Times with an offset keep it. Defaults to UTC.
        :type utc_offset: str, optional
        """
        if file is not unset:
            kwargs["file"] = file
        if utc_offset is not unset:
            kwargs["utc_offset"] = utc_offset
        super().__init__(kwargs)
