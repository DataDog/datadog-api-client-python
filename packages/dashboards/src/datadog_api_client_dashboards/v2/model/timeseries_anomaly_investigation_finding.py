# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelComposed,
    cached_property,
)


class TimeseriesAnomalyInvestigationFinding(ModelComposed):
    def __init__(self, **kwargs):
        """
        Deterministic explanation for a detected anomaly.

        :param description: Deterministic explanation of the finding.
        :type description: str

        :param headline: Concise, deterministic finding title.
        :type headline: str

        :param tag: Structured tag evidence for an influential-tag finding.
        :type tag: TimeseriesAnomalyInvestigationFindingTag

        :param type: Finding category for an influential tag.
        :type type: TimeseriesAnomalyInvestigationInfluentialTagFindingType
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
        from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_influential_tag_finding import (
            TimeseriesAnomalyInvestigationInfluentialTagFinding,
        )
        from datadog_api_client_dashboards.v2.model.timeseries_anomaly_investigation_anomaly_finding import (
            TimeseriesAnomalyInvestigationAnomalyFinding,
        )

        return {
            "oneOf": [
                TimeseriesAnomalyInvestigationInfluentialTagFinding,
                TimeseriesAnomalyInvestigationAnomalyFinding,
            ],
        }
