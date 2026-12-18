# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    unset,
    UnsetType,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.experiments_holdout_analysis_plan_v2_attributes import (
        ExperimentsHoldoutAnalysisPlanV2Attributes,
    )
    from datadog_api_client.v2.model.experiments_create_experiment_v2_request_data_attributes_decision_metrics_items import (
        ExperimentsCreateExperimentV2RequestDataAttributesDecisionMetricsItems,
    )
    from datadog_api_client.v2.model.experiments_create_experiment_v2_request_data_attributes_split_by_properties_items import (
        ExperimentsCreateExperimentV2RequestDataAttributesSplitByPropertiesItems,
    )


class ExperimentsCreateExternalHoldoutV2RequestAttributes(ModelNormal):
    validations = {
        "decision_metrics": {
            "min_items": 1,
        },
        "key": {
            "max_length": 255,
            "min_length": 1,
        },
        "name": {
            "max_length": 255,
            "min_length": 1,
        },
        "split_by_properties": {
            "max_items": 0,
        },
        "status_quo_weight": {
            "exclusive_maximum": 1,
            "exclusive_minimum": 0,
        },
        "traffic_allocation": {
            "inclusive_maximum": 1,
            "exclusive_minimum": 0,
        },
    }

    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.experiments_holdout_analysis_plan_v2_attributes import (
            ExperimentsHoldoutAnalysisPlanV2Attributes,
        )
        from datadog_api_client.v2.model.experiments_create_experiment_v2_request_data_attributes_decision_metrics_items import (
            ExperimentsCreateExperimentV2RequestDataAttributesDecisionMetricsItems,
        )
        from datadog_api_client.v2.model.experiments_create_experiment_v2_request_data_attributes_split_by_properties_items import (
            ExperimentsCreateExperimentV2RequestDataAttributesSplitByPropertiesItems,
        )

        return {
            "analysis_end": (datetime,),
            "analysis_plan": (ExperimentsHoldoutAnalysisPlanV2Attributes,),
            "analysis_start": (datetime,),
            "covered_experiment_ids": ([UUID],),
            "decision_metrics": ([ExperimentsCreateExperimentV2RequestDataAttributesDecisionMetricsItems],),
            "experiment_inclusion_end": (datetime,),
            "experiment_inclusion_start": (datetime,),
            "exposure_sql_model_id": (UUID,),
            "key": (str,),
            "name": (str,),
            "split_by_properties": ([ExperimentsCreateExperimentV2RequestDataAttributesSplitByPropertiesItems],),
            "status_quo_weight": (float,),
            "subject_type_id": (UUID,),
            "traffic_allocation": (float,),
            "uses_datadog_feature_flags": (bool,),
        }

    attribute_map = {
        "analysis_end": "analysis_end",
        "analysis_plan": "analysis_plan",
        "analysis_start": "analysis_start",
        "covered_experiment_ids": "covered_experiment_ids",
        "decision_metrics": "decision_metrics",
        "experiment_inclusion_end": "experiment_inclusion_end",
        "experiment_inclusion_start": "experiment_inclusion_start",
        "exposure_sql_model_id": "exposure_sql_model_id",
        "key": "key",
        "name": "name",
        "split_by_properties": "split_by_properties",
        "status_quo_weight": "status_quo_weight",
        "subject_type_id": "subject_type_id",
        "traffic_allocation": "traffic_allocation",
        "uses_datadog_feature_flags": "uses_datadog_feature_flags",
    }

    def __init__(
        self_,
        analysis_end: datetime,
        analysis_start: datetime,
        decision_metrics: List[ExperimentsCreateExperimentV2RequestDataAttributesDecisionMetricsItems],
        experiment_inclusion_end: datetime,
        experiment_inclusion_start: datetime,
        exposure_sql_model_id: UUID,
        key: str,
        name: str,
        status_quo_weight: float,
        subject_type_id: UUID,
        traffic_allocation: float,
        uses_datadog_feature_flags: bool,
        analysis_plan: Union[ExperimentsHoldoutAnalysisPlanV2Attributes, UnsetType] = unset,
        covered_experiment_ids: Union[List[UUID], UnsetType] = unset,
        split_by_properties: Union[
            List[ExperimentsCreateExperimentV2RequestDataAttributesSplitByPropertiesItems], UnsetType
        ] = unset,
        **kwargs,
    ):
        """
        Attributes for creating an external holdout served by your own flagging system.

        :param analysis_end: End of the holdout analysis window (RFC 3339). Must be after ``analysis_start``.
        :type analysis_end: datetime

        :param analysis_plan: Shared statistical analysis settings for both holdout phases.
        :type analysis_plan: ExperimentsHoldoutAnalysisPlanV2Attributes, optional

        :param analysis_start: Start of the holdout analysis window (RFC 3339). Must be at or after ``experiment_inclusion_end``.
        :type analysis_start: datetime

        :param covered_experiment_ids: Optional experiment UUIDs to seed on this ``EXTERNAL`` holdout.
        :type covered_experiment_ids: [UUID], optional

        :param decision_metrics: Primary and secondary decision metrics. Exactly one entry must have ``is_primary`` set to ``true``.
        :type decision_metrics: [ExperimentsCreateExperimentV2RequestDataAttributesDecisionMetricsItems]

        :param experiment_inclusion_end: End of the experiment inclusion window (RFC 3339). Must be after ``experiment_inclusion_start``.
        :type experiment_inclusion_end: datetime

        :param experiment_inclusion_start: Start of the experiment inclusion window (RFC 3339). May be in the past for an ``EXTERNAL`` holdout.
        :type experiment_inclusion_start: datetime

        :param exposure_sql_model_id: Exposure SQL model UUID that provides holdout exposures.
        :type exposure_sql_model_id: UUID

        :param key: Holdout key logged in the exposure SQL model.
        :type key: str

        :param name: Display name of the holdout.
        :type name: str

        :param split_by_properties: Split properties for warehouse-backed holdouts. If provided, the list must be empty.
        :type split_by_properties: [ExperimentsCreateExperimentV2RequestDataAttributesSplitByPropertiesItems], optional

        :param status_quo_weight: Fraction of traffic in the status quo variant of an ``EXTERNAL`` holdout. Must be greater than 0 and less than 1.
        :type status_quo_weight: float

        :param subject_type_id: UUID of the holdout's subject type.
        :type subject_type_id: UUID

        :param traffic_allocation: Fraction of eligible subjects enrolled in the holdout, greater than 0 and at most 1.
        :type traffic_allocation: float

        :param uses_datadog_feature_flags: Set to ``false`` when your own flagging system serves traffic and Datadog only analyzes exposures.
        :type uses_datadog_feature_flags: bool
        """
        if analysis_plan is not unset:
            kwargs["analysis_plan"] = analysis_plan
        if covered_experiment_ids is not unset:
            kwargs["covered_experiment_ids"] = covered_experiment_ids
        if split_by_properties is not unset:
            kwargs["split_by_properties"] = split_by_properties
        super().__init__(kwargs)

        self_.analysis_end = analysis_end
        self_.analysis_start = analysis_start
        self_.decision_metrics = decision_metrics
        self_.experiment_inclusion_end = experiment_inclusion_end
        self_.experiment_inclusion_start = experiment_inclusion_start
        self_.exposure_sql_model_id = exposure_sql_model_id
        self_.key = key
        self_.name = name
        self_.status_quo_weight = status_quo_weight
        self_.subject_type_id = subject_type_id
        self_.traffic_allocation = traffic_allocation
        self_.uses_datadog_feature_flags = uses_datadog_feature_flags
