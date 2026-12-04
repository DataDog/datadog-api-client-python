# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_experiments.v2.model.experiments_analysis_plan_v2_mutation_response_data_attributes_bayesian_prior import (
        ExperimentsAnalysisPlanV2MutationResponseDataAttributesBayesianPrior,
    )
    from datadog_api_client_experiments.v2.model.experiments_analysis_plan_v2_dto_data_attributes_confidence_interval_method import (
        ExperimentsAnalysisPlanV2DTODataAttributesConfidenceIntervalMethod,
    )


class ExperimentsAnalysisPlanV2MutationResponseDataAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_experiments.v2.model.experiments_analysis_plan_v2_mutation_response_data_attributes_bayesian_prior import (
            ExperimentsAnalysisPlanV2MutationResponseDataAttributesBayesianPrior,
        )
        from datadog_api_client_experiments.v2.model.experiments_analysis_plan_v2_dto_data_attributes_confidence_interval_method import (
            ExperimentsAnalysisPlanV2DTODataAttributesConfidenceIntervalMethod,
        )

        return {
            "bayesian_prior": (ExperimentsAnalysisPlanV2MutationResponseDataAttributesBayesianPrior,),
            "confidence_interval_method": (ExperimentsAnalysisPlanV2DTODataAttributesConfidenceIntervalMethod,),
            "confidence_level": (float,),
            "cuped_lookback_period_days": (int,),
            "experiment_auto_end_days": (int,),
            "experiment_min_duration": (int,),
            "experiment_min_sample_size": (int,),
            "has_custom_analysis_settings": (bool,),
            "is_cuped_enabled": (bool,),
            "is_multiple_testing_correction_enabled": (bool,),
            "preferential_bonferroni_primary_metric_weight": (float,),
            "target_duration_days": (int, none_type),
        }

    attribute_map = {
        "bayesian_prior": "bayesian_prior",
        "confidence_interval_method": "confidence_interval_method",
        "confidence_level": "confidence_level",
        "cuped_lookback_period_days": "cuped_lookback_period_days",
        "experiment_auto_end_days": "experiment_auto_end_days",
        "experiment_min_duration": "experiment_min_duration",
        "experiment_min_sample_size": "experiment_min_sample_size",
        "has_custom_analysis_settings": "has_custom_analysis_settings",
        "is_cuped_enabled": "is_cuped_enabled",
        "is_multiple_testing_correction_enabled": "is_multiple_testing_correction_enabled",
        "preferential_bonferroni_primary_metric_weight": "preferential_bonferroni_primary_metric_weight",
        "target_duration_days": "target_duration_days",
    }

    def __init__(
        self_,
        bayesian_prior: Union[ExperimentsAnalysisPlanV2MutationResponseDataAttributesBayesianPrior, UnsetType] = unset,
        confidence_interval_method: Union[
            ExperimentsAnalysisPlanV2DTODataAttributesConfidenceIntervalMethod, UnsetType
        ] = unset,
        confidence_level: Union[float, UnsetType] = unset,
        cuped_lookback_period_days: Union[int, UnsetType] = unset,
        experiment_auto_end_days: Union[int, UnsetType] = unset,
        experiment_min_duration: Union[int, UnsetType] = unset,
        experiment_min_sample_size: Union[int, UnsetType] = unset,
        has_custom_analysis_settings: Union[bool, UnsetType] = unset,
        is_cuped_enabled: Union[bool, UnsetType] = unset,
        is_multiple_testing_correction_enabled: Union[bool, UnsetType] = unset,
        preferential_bonferroni_primary_metric_weight: Union[float, UnsetType] = unset,
        target_duration_days: Union[int, none_type, UnsetType] = unset,
        **kwargs,
    ):
        """
        Statistical settings and duration targets in the saved analysis plan.

        :param bayesian_prior: Parameters of the prior distribution used for Bayesian analysis.
        :type bayesian_prior: ExperimentsAnalysisPlanV2MutationResponseDataAttributesBayesianPrior, optional

        :param confidence_interval_method: Statistical method used to calculate the experiment results.
        :type confidence_interval_method: ExperimentsAnalysisPlanV2DTODataAttributesConfidenceIntervalMethod, optional

        :param confidence_level: Confidence level used for statistical analysis, expressed as a fraction.
        :type confidence_level: float, optional

        :param cuped_lookback_period_days: Number of days of pre-experiment data used for CUPED variance reduction.
        :type cuped_lookback_period_days: int, optional

        :param experiment_auto_end_days: Number of days configured for the experiment to end automatically.
        :type experiment_auto_end_days: int, optional

        :param experiment_min_duration: Minimum experiment duration in days configured in the analysis plan.
        :type experiment_min_duration: int, optional

        :param experiment_min_sample_size: Minimum sample size configured in the analysis plan.
        :type experiment_min_sample_size: int, optional

        :param has_custom_analysis_settings: Whether the experiment has custom analysis settings.
        :type has_custom_analysis_settings: bool, optional

        :param is_cuped_enabled: Whether CUPED uses pre-experiment data to reduce variance in the analysis.
        :type is_cuped_enabled: bool, optional

        :param is_multiple_testing_correction_enabled: Whether the analysis adjusts for testing multiple hypotheses.
        :type is_multiple_testing_correction_enabled: bool, optional

        :param preferential_bonferroni_primary_metric_weight: Weight assigned to the primary metric in the preferential Bonferroni correction.
        :type preferential_bonferroni_primary_metric_weight: float, optional

        :param target_duration_days: Planned experiment duration in days.
        :type target_duration_days: int, none_type, optional
        """
        if bayesian_prior is not unset:
            kwargs["bayesian_prior"] = bayesian_prior
        if confidence_interval_method is not unset:
            kwargs["confidence_interval_method"] = confidence_interval_method
        if confidence_level is not unset:
            kwargs["confidence_level"] = confidence_level
        if cuped_lookback_period_days is not unset:
            kwargs["cuped_lookback_period_days"] = cuped_lookback_period_days
        if experiment_auto_end_days is not unset:
            kwargs["experiment_auto_end_days"] = experiment_auto_end_days
        if experiment_min_duration is not unset:
            kwargs["experiment_min_duration"] = experiment_min_duration
        if experiment_min_sample_size is not unset:
            kwargs["experiment_min_sample_size"] = experiment_min_sample_size
        if has_custom_analysis_settings is not unset:
            kwargs["has_custom_analysis_settings"] = has_custom_analysis_settings
        if is_cuped_enabled is not unset:
            kwargs["is_cuped_enabled"] = is_cuped_enabled
        if is_multiple_testing_correction_enabled is not unset:
            kwargs["is_multiple_testing_correction_enabled"] = is_multiple_testing_correction_enabled
        if preferential_bonferroni_primary_metric_weight is not unset:
            kwargs["preferential_bonferroni_primary_metric_weight"] = preferential_bonferroni_primary_metric_weight
        if target_duration_days is not unset:
            kwargs["target_duration_days"] = target_duration_days
        super().__init__(kwargs)
