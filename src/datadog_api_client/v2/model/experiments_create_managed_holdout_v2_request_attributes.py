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
    from datadog_api_client.v2.model.experiments_holdout_filter_type import ExperimentsHoldoutFilterType
    from datadog_api_client.v2.model.experiments_create_experiment_v2_request_data_attributes_split_by_properties_items import (
        ExperimentsCreateExperimentV2RequestDataAttributesSplitByPropertiesItems,
    )


class ExperimentsCreateManagedHoldoutV2RequestAttributes(ModelNormal):
    validations = {
        "decision_metrics": {
            "min_items": 1,
        },
        "name": {
            "max_length": 255,
            "min_length": 1,
        },
        "split_by_properties": {
            "max_items": 100,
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
        from datadog_api_client.v2.model.experiments_holdout_filter_type import ExperimentsHoldoutFilterType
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
            "holdout_type": (ExperimentsHoldoutFilterType,),
            "name": (str,),
            "split_by_properties": ([ExperimentsCreateExperimentV2RequestDataAttributesSplitByPropertiesItems],),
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
        "holdout_type": "holdout_type",
        "name": "name",
        "split_by_properties": "split_by_properties",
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
        holdout_type: ExperimentsHoldoutFilterType,
        name: str,
        subject_type_id: UUID,
        traffic_allocation: float,
        analysis_plan: Union[ExperimentsHoldoutAnalysisPlanV2Attributes, UnsetType] = unset,
        covered_experiment_ids: Union[List[UUID], UnsetType] = unset,
        exposure_sql_model_id: Union[UUID, UnsetType] = unset,
        split_by_properties: Union[
            List[ExperimentsCreateExperimentV2RequestDataAttributesSplitByPropertiesItems], UnsetType
        ] = unset,
        uses_datadog_feature_flags: Union[bool, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes for creating a holdout served by Datadog feature flags. ``uses_datadog_feature_flags`` defaults to ``true`` when omitted.

        :param analysis_end: End of the holdout analysis window (RFC 3339). Must be after ``analysis_start``.
        :type analysis_end: datetime

        :param analysis_plan: Shared statistical analysis settings for both holdout phases.
        :type analysis_plan: ExperimentsHoldoutAnalysisPlanV2Attributes, optional

        :param analysis_start: Start of the holdout analysis window (RFC 3339). Must be at or after ``experiment_inclusion_end``.
        :type analysis_start: datetime

        :param covered_experiment_ids: Optional experiment UUIDs to seed on a ``SELECTIVE`` holdout. Not valid for ``GLOBAL``.
        :type covered_experiment_ids: [UUID], optional

        :param decision_metrics: Primary and secondary decision metrics. Exactly one entry must have ``is_primary`` set to ``true``.
        :type decision_metrics: [ExperimentsCreateExperimentV2RequestDataAttributesDecisionMetricsItems]

        :param experiment_inclusion_end: End of the experiment inclusion window (RFC 3339). Must be after ``experiment_inclusion_start``.
        :type experiment_inclusion_end: datetime

        :param experiment_inclusion_start: Start of the experiment inclusion window (RFC 3339). Cannot be in the past for a ``MANAGED`` holdout.
        :type experiment_inclusion_start: datetime

        :param exposure_sql_model_id: Optional exposure SQL model UUID for customer-logged ``MANAGED`` holdouts.
        :type exposure_sql_model_id: UUID, optional

        :param holdout_type: Coverage type for a ``MANAGED`` holdout.
        :type holdout_type: ExperimentsHoldoutFilterType

        :param name: Display name of the holdout.
        :type name: str

        :param split_by_properties: Datadog split-by properties. Omit or supply an empty list for warehouse-backed holdouts.
        :type split_by_properties: [ExperimentsCreateExperimentV2RequestDataAttributesSplitByPropertiesItems], optional

        :param subject_type_id: UUID of the holdout's subject type.
        :type subject_type_id: UUID

        :param traffic_allocation: Fraction of eligible subjects enrolled in the holdout, greater than 0 and at most 1.
        :type traffic_allocation: float

        :param uses_datadog_feature_flags: Whether Datadog serves this holdout through its feature flags. Defaults to ``true`` when omitted.
        :type uses_datadog_feature_flags: bool, optional
        """
        if analysis_plan is not unset:
            kwargs["analysis_plan"] = analysis_plan
        if covered_experiment_ids is not unset:
            kwargs["covered_experiment_ids"] = covered_experiment_ids
        if exposure_sql_model_id is not unset:
            kwargs["exposure_sql_model_id"] = exposure_sql_model_id
        if split_by_properties is not unset:
            kwargs["split_by_properties"] = split_by_properties
        if uses_datadog_feature_flags is not unset:
            kwargs["uses_datadog_feature_flags"] = uses_datadog_feature_flags
        super().__init__(kwargs)

        self_.analysis_end = analysis_end
        self_.analysis_start = analysis_start
        self_.decision_metrics = decision_metrics
        self_.experiment_inclusion_end = experiment_inclusion_end
        self_.experiment_inclusion_start = experiment_inclusion_start
        self_.holdout_type = holdout_type
        self_.name = name
        self_.subject_type_id = subject_type_id
        self_.traffic_allocation = traffic_allocation
