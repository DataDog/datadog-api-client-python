# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class GpuBenchmarkDeploymentSettingDiff(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "field": (str,),
            "_from": (str,),
            "from_source": (str,),
            "role": (str,),
            "to": (str,),
            "to_source": (str,),
        }

    attribute_map = {
        "field": "field",
        "_from": "from",
        "from_source": "from_source",
        "role": "role",
        "to": "to",
        "to_source": "to_source",
    }

    def __init__(
        self_,
        field: str,
        _from: str,
        to: str,
        from_source: Union[str, UnsetType] = unset,
        role: Union[str, UnsetType] = unset,
        to_source: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        A setting of the deployment's start capture ( ``deployment_config.start`` ) that differs between the two runs.

        :param field: ``engine`` , ``engine_version`` , ``model`` , a group field such as ``tensor_parallel`` , or ``settings.<name>`` for an engine setting.
        :type field: str

        :param _from: The value of the run compared with, empty when it was not reported.
        :type _from: str

        :param from_source: Where the engine setting of the run compared with was read: ``manifest`` , ``metrics`` , ``endpoint`` , ``declared`` or ``baseten_api``.
        :type from_source: str, optional

        :param role: The group's role, matched between the runs. Omitted for the capture's own fields.
        :type role: str, optional

        :param to: The value of the run, empty when it was not reported.
        :type to: str

        :param to_source: Where the engine setting of the run was read.
        :type to_source: str, optional
        """
        if from_source is not unset:
            kwargs["from_source"] = from_source
        if role is not unset:
            kwargs["role"] = role
        if to_source is not unset:
            kwargs["to_source"] = to_source
        super().__init__(kwargs)

        self_.field = field
        self_._from = _from
        self_.to = to
