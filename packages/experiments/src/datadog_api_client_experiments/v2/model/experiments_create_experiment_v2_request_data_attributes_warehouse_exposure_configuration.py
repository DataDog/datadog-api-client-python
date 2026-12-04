# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
)


if TYPE_CHECKING:
    from datadog_api_client_experiments.v2.model.experiments_warehouse_entry_point import ExperimentsWarehouseEntryPoint


class ExperimentsCreateExperimentV2RequestDataAttributesWarehouseExposureConfiguration(ModelNormal):
    validations = {
        "experiment_key": {
            "max_length": 255,
            "min_length": 1,
        },
    }
    _nullable = True

    @cached_property
    def openapi_types(_):
        from datadog_api_client_experiments.v2.model.experiments_warehouse_entry_point import (
            ExperimentsWarehouseEntryPoint,
        )

        return {
            "entry_point": (ExperimentsWarehouseEntryPoint,),
            "experiment_key": (str,),
            "exposure_sql_model_id": (str,),
        }

    attribute_map = {
        "entry_point": "entry_point",
        "experiment_key": "experiment_key",
        "exposure_sql_model_id": "exposure_sql_model_id",
    }

    def __init__(
        self_,
        entry_point: Union[ExperimentsWarehouseEntryPoint, none_type],
        experiment_key: str,
        exposure_sql_model_id: str,
        **kwargs,
    ):
        """
        Warehouse model and experiment key used to read assignment data.

        :param entry_point: Optional Warehouse measure that scopes analyzed subjects.
        :type entry_point: ExperimentsWarehouseEntryPoint, none_type

        :param experiment_key: Warehouse experiment key. Must not be blank.
        :type experiment_key: str

        :param exposure_sql_model_id: ID of the exposure SQL model that provides assignment data.
        :type exposure_sql_model_id: str
        """
        super().__init__(kwargs)

        self_.entry_point = entry_point
        self_.experiment_key = experiment_key
        self_.exposure_sql_model_id = exposure_sql_model_id
