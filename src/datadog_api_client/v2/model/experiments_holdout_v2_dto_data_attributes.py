# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    none_type,
    unset,
    UnsetType,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.experiments_holdout_configuration_v2 import ExperimentsHoldoutConfigurationV2
    from datadog_api_client.v2.model.experiments_experiment_holdout_v2_dto_data_attributes_holdout_type import (
        ExperimentsExperimentHoldoutV2DTODataAttributesHoldoutType,
    )
    from datadog_api_client.v2.model.experiments_holdout_v2_dto_data_attributes_state import (
        ExperimentsHoldoutV2DTODataAttributesState,
    )


class ExperimentsHoldoutV2DTODataAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.experiments_holdout_configuration_v2 import ExperimentsHoldoutConfigurationV2
        from datadog_api_client.v2.model.experiments_experiment_holdout_v2_dto_data_attributes_holdout_type import (
            ExperimentsExperimentHoldoutV2DTODataAttributesHoldoutType,
        )
        from datadog_api_client.v2.model.experiments_holdout_v2_dto_data_attributes_state import (
            ExperimentsHoldoutV2DTODataAttributesState,
        )

        return {
            "analysis_end": (datetime,),
            "analysis_start": (datetime,),
            "configuration": (ExperimentsHoldoutConfigurationV2,),
            "experiment_inclusion_end": (datetime,),
            "experiment_inclusion_start": (datetime,),
            "exposure_sql_model_id": (UUID, none_type),
            "holdout_type": (ExperimentsExperimentHoldoutV2DTODataAttributesHoldoutType,),
            "key": (str,),
            "name": (str,),
            "state": (ExperimentsHoldoutV2DTODataAttributesState,),
            "status_quo_weight": (float,),
            "subject_type_id": (UUID,),
            "traffic_allocation": (float,),
            "uses_datadog_feature_flags": (bool,),
        }

    attribute_map = {
        "analysis_end": "analysis_end",
        "analysis_start": "analysis_start",
        "configuration": "configuration",
        "experiment_inclusion_end": "experiment_inclusion_end",
        "experiment_inclusion_start": "experiment_inclusion_start",
        "exposure_sql_model_id": "exposure_sql_model_id",
        "holdout_type": "holdout_type",
        "key": "key",
        "name": "name",
        "state": "state",
        "status_quo_weight": "status_quo_weight",
        "subject_type_id": "subject_type_id",
        "traffic_allocation": "traffic_allocation",
        "uses_datadog_feature_flags": "uses_datadog_feature_flags",
    }

    def __init__(
        self_,
        analysis_end: Union[datetime, UnsetType] = unset,
        analysis_start: Union[datetime, UnsetType] = unset,
        configuration: Union[ExperimentsHoldoutConfigurationV2, UnsetType] = unset,
        experiment_inclusion_end: Union[datetime, UnsetType] = unset,
        experiment_inclusion_start: Union[datetime, UnsetType] = unset,
        exposure_sql_model_id: Union[UUID, none_type, UnsetType] = unset,
        holdout_type: Union[ExperimentsExperimentHoldoutV2DTODataAttributesHoldoutType, none_type, UnsetType] = unset,
        key: Union[str, UnsetType] = unset,
        name: Union[str, UnsetType] = unset,
        state: Union[ExperimentsHoldoutV2DTODataAttributesState, UnsetType] = unset,
        status_quo_weight: Union[float, UnsetType] = unset,
        subject_type_id: Union[UUID, UnsetType] = unset,
        traffic_allocation: Union[float, UnsetType] = unset,
        uses_datadog_feature_flags: Union[bool, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of a holdout record.

        :param analysis_end: End of the holdout analysis window.
        :type analysis_end: datetime, optional

        :param analysis_start: Start of the holdout analysis window.
        :type analysis_start: datetime, optional

        :param configuration: Writable metric groups and split properties returned when ``include=configuration`` is requested.
        :type configuration: ExperimentsHoldoutConfigurationV2, optional

        :param experiment_inclusion_end: End of the experiment inclusion window.
        :type experiment_inclusion_end: datetime, optional

        :param experiment_inclusion_start: Start of the experiment inclusion window.
        :type experiment_inclusion_start: datetime, optional

        :param exposure_sql_model_id: Exposure SQL model UUID for warehouse-backed holdouts. Null for Datadog-logged holdouts.
        :type exposure_sql_model_id: UUID, none_type, optional

        :param holdout_type: How Datadog serves a MANAGED holdout. GLOBAL holdouts apply to every eligible experiment of a subject type. SELECTIVE holdouts apply only to the experiments attached to them. Null for EXTERNAL holdouts.
        :type holdout_type: ExperimentsExperimentHoldoutV2DTODataAttributesHoldoutType, none_type, optional

        :param key: Unique key of the holdout.
        :type key: str, optional

        :param name: Display name of the holdout.
        :type name: str, optional

        :param state: Lifecycle phase of the holdout.
        :type state: ExperimentsHoldoutV2DTODataAttributesState, optional

        :param status_quo_weight: Read-only after creation. Fraction of traffic in the status quo variant of an ``EXTERNAL`` holdout. Returned only when ``include=configuration`` is requested.
        :type status_quo_weight: float, optional

        :param subject_type_id: UUID of the holdout's subject type.
        :type subject_type_id: UUID, optional

        :param traffic_allocation: Fraction of eligible subjects enrolled in the holdout, from 0 to 1.
        :type traffic_allocation: float, optional

        :param uses_datadog_feature_flags: Whether Datadog serves this holdout through its feature flags. When false, your flagging system serves the holdout and Datadog analyzes its exposures.
        :type uses_datadog_feature_flags: bool, optional
        """
        if analysis_end is not unset:
            kwargs["analysis_end"] = analysis_end
        if analysis_start is not unset:
            kwargs["analysis_start"] = analysis_start
        if configuration is not unset:
            kwargs["configuration"] = configuration
        if experiment_inclusion_end is not unset:
            kwargs["experiment_inclusion_end"] = experiment_inclusion_end
        if experiment_inclusion_start is not unset:
            kwargs["experiment_inclusion_start"] = experiment_inclusion_start
        if exposure_sql_model_id is not unset:
            kwargs["exposure_sql_model_id"] = exposure_sql_model_id
        if holdout_type is not unset:
            kwargs["holdout_type"] = holdout_type
        if key is not unset:
            kwargs["key"] = key
        if name is not unset:
            kwargs["name"] = name
        if state is not unset:
            kwargs["state"] = state
        if status_quo_weight is not unset:
            kwargs["status_quo_weight"] = status_quo_weight
        if subject_type_id is not unset:
            kwargs["subject_type_id"] = subject_type_id
        if traffic_allocation is not unset:
            kwargs["traffic_allocation"] = traffic_allocation
        if uses_datadog_feature_flags is not unset:
            kwargs["uses_datadog_feature_flags"] = uses_datadog_feature_flags
        super().__init__(kwargs)
