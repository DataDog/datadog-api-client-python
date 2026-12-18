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
    from datadog_api_client.v2.model.experiments_holdout_metric_group_v2 import ExperimentsHoldoutMetricGroupV2
    from datadog_api_client.v2.model.experiments_create_experiment_v2_request_data_attributes_decision_metrics_items import (
        ExperimentsCreateExperimentV2RequestDataAttributesDecisionMetricsItems,
    )
    from datadog_api_client.v2.model.experiments_create_experiment_v2_request_data_attributes_split_by_properties_items import (
        ExperimentsCreateExperimentV2RequestDataAttributesSplitByPropertiesItems,
    )


class ExperimentsHoldoutConfigurationV2(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.experiments_holdout_metric_group_v2 import ExperimentsHoldoutMetricGroupV2
        from datadog_api_client.v2.model.experiments_create_experiment_v2_request_data_attributes_decision_metrics_items import (
            ExperimentsCreateExperimentV2RequestDataAttributesDecisionMetricsItems,
        )
        from datadog_api_client.v2.model.experiments_create_experiment_v2_request_data_attributes_split_by_properties_items import (
            ExperimentsCreateExperimentV2RequestDataAttributesSplitByPropertiesItems,
        )

        return {
            "additional_metric_groups": ([ExperimentsHoldoutMetricGroupV2],),
            "decision_metrics": ([ExperimentsCreateExperimentV2RequestDataAttributesDecisionMetricsItems],),
            "split_by_properties": ([ExperimentsCreateExperimentV2RequestDataAttributesSplitByPropertiesItems],),
        }

    attribute_map = {
        "additional_metric_groups": "additional_metric_groups",
        "decision_metrics": "decision_metrics",
        "split_by_properties": "split_by_properties",
    }

    def __init__(
        self_,
        additional_metric_groups: Union[List[ExperimentsHoldoutMetricGroupV2], UnsetType] = unset,
        decision_metrics: Union[
            List[ExperimentsCreateExperimentV2RequestDataAttributesDecisionMetricsItems], UnsetType
        ] = unset,
        split_by_properties: Union[
            List[ExperimentsCreateExperimentV2RequestDataAttributesSplitByPropertiesItems], UnsetType
        ] = unset,
        **kwargs,
    ):
        """
        Writable metric groups and split properties returned when ``include=configuration`` is requested.

        :param additional_metric_groups: Non-decision metric groups configured on the holdout.
        :type additional_metric_groups: [ExperimentsHoldoutMetricGroupV2], optional

        :param decision_metrics: Primary and secondary decision metrics. Omitted when the holdout has no decision metric group.
        :type decision_metrics: [ExperimentsCreateExperimentV2RequestDataAttributesDecisionMetricsItems], optional

        :param split_by_properties: Datadog split-by properties configured on the holdout.
        :type split_by_properties: [ExperimentsCreateExperimentV2RequestDataAttributesSplitByPropertiesItems], optional
        """
        if additional_metric_groups is not unset:
            kwargs["additional_metric_groups"] = additional_metric_groups
        if decision_metrics is not unset:
            kwargs["decision_metrics"] = decision_metrics
        if split_by_properties is not unset:
            kwargs["split_by_properties"] = split_by_properties
        super().__init__(kwargs)
