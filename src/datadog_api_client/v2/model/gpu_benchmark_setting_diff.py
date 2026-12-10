# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class GpuBenchmarkSettingDiff(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "field": (str,),
            "_from": (str,),
            "to": (str,),
        }

    attribute_map = {
        "field": "field",
        "_from": "from",
        "to": "to",
    }

    def __init__(self_, field: str, _from: str, to: str, **kwargs):
        """
        A field of the run definition that differs, as the runs' snapshots name it.

        :param field: The field, for example ``workload.concurrency`` or ``endpoint.extra_body``.
        :type field: str

        :param _from: The value of the run compared with.
        :type _from: str

        :param to: The value of the run.
        :type to: str
        """
        super().__init__(kwargs)

        self_.field = field
        self_._from = _from
        self_.to = to
