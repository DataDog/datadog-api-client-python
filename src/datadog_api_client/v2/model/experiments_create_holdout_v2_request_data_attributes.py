# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class ExperimentsCreateHoldoutV2RequestDataAttributes(ModelComposed):
    def __init__(self, **kwargs):
        """
        Attributes for creating a holdout. ``uses_datadog_feature_flags`` defaults to ``true`` when omitted.

        :param analysis_end: End of the holdout analysis window (RFC 3339). Must be after `analysis_start`.
        :type analysis_end: datetime

        :param analysis_plan: Shared statistical analysis settings for both holdout phases.
        :type analysis_plan: ExperimentsHoldoutAnalysisPlanV2Attributes, optional

        :param analysis_start: Start of the holdout analysis window (RFC 3339). Must be at or after `experiment_inclusion_end`.
        :type analysis_start: datetime

        :param covered_experiment_ids: Optional experiment UUIDs to seed on a `SELECTIVE` holdout. Not valid for `GLOBAL`.
        :type covered_experiment_ids: [UUID], optional

        :param decision_metrics: Primary and secondary decision metrics. Exactly one entry must have `is_primary` set to `true`.
        :type decision_metrics: [ExperimentsCreateExperimentV2RequestDataAttributesDecisionMetricsItems]

        :param experiment_inclusion_end: End of the experiment inclusion window (RFC 3339). Must be after `experiment_inclusion_start`.
        :type experiment_inclusion_end: datetime

        :param experiment_inclusion_start: Start of the experiment inclusion window (RFC 3339). Cannot be in the past for a `MANAGED` holdout.
        :type experiment_inclusion_start: datetime

        :param exposure_sql_model_id: Optional exposure SQL model UUID for customer-logged `MANAGED` holdouts.
        :type exposure_sql_model_id: UUID, optional

        :param holdout_type: Coverage type for a `MANAGED` holdout.
        :type holdout_type: ExperimentsHoldoutFilterType

        :param name: Display name of the holdout.
        :type name: str

        :param split_by_properties: Datadog split-by properties. Omit or supply an empty list for warehouse-backed holdouts.
        :type split_by_properties: [ExperimentsCreateExperimentV2RequestDataAttributesSplitByPropertiesItems], optional

        :param subject_type_id: UUID of the holdout's subject type.
        :type subject_type_id: UUID

        :param traffic_allocation: Fraction of eligible subjects enrolled in the holdout, greater than 0 and at most 1.
        :type traffic_allocation: float

        :param uses_datadog_feature_flags: Whether Datadog serves this holdout through its feature flags. Defaults to `true` when omitted.
        :type uses_datadog_feature_flags: bool, optional

        :param key: Holdout key logged in the exposure SQL model.
        :type key: str

        :param status_quo_weight: Fraction of traffic in the status quo variant of an `EXTERNAL` holdout. Must be greater than 0 and less than 1.
        :type status_quo_weight: float
        """
        super().__init__(kwargs)

    @cached_property
    def _composed_schemas(_):
        # we need this here to make our import statements work
        # we must store _composed_schemas in here so the code is only run
        # when we invoke this method. If we kept this at the class
        # level we would get an error because the class level
        # code would be run when this module is imported, and these composed
        # classes don't exist yet because their module has not finished
        # loading
        from datadog_api_client.v2.model.experiments_create_managed_holdout_v2_request_attributes import (
            ExperimentsCreateManagedHoldoutV2RequestAttributes,
        )
        from datadog_api_client.v2.model.experiments_create_external_holdout_v2_request_attributes import (
            ExperimentsCreateExternalHoldoutV2RequestAttributes,
        )

        return {
            "oneOf": [
                ExperimentsCreateManagedHoldoutV2RequestAttributes,
                ExperimentsCreateExternalHoldoutV2RequestAttributes,
            ],
        }
