"""
Create a holdout returns "Created" response
"""

from datetime import datetime
from dateutil.relativedelta import relativedelta
from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.experiments_api import ExperimentsApi
from datadog_api_client.v2.model.experiments_create_experiment_v2_request_data_attributes_decision_metrics_items import (
    ExperimentsCreateExperimentV2RequestDataAttributesDecisionMetricsItems,
)
from datadog_api_client.v2.model.experiments_create_holdout_v2_request import ExperimentsCreateHoldoutV2Request
from datadog_api_client.v2.model.experiments_create_holdout_v2_request_data import ExperimentsCreateHoldoutV2RequestData
from datadog_api_client.v2.model.experiments_create_managed_holdout_v2_request_attributes import (
    ExperimentsCreateManagedHoldoutV2RequestAttributes,
)
from datadog_api_client.v2.model.experiments_holdout_filter_type import ExperimentsHoldoutFilterType
from datadog_api_client.v2.model.experiments_holdout_v2_dto_data_type import ExperimentsHoldoutV2DTODataType

# there is a valid "experiment_metric" in the system
EXPERIMENT_METRIC_DATA_ID = environ["EXPERIMENT_METRIC_DATA_ID"]

# there is a valid "experiment_subject_type" in the system
EXPERIMENT_SUBJECT_TYPE_DATA_ID = environ["EXPERIMENT_SUBJECT_TYPE_DATA_ID"]

body = ExperimentsCreateHoldoutV2Request(
    data=ExperimentsCreateHoldoutV2RequestData(
        attributes=ExperimentsCreateManagedHoldoutV2RequestAttributes(
            analysis_end=(datetime.now() + relativedelta(days=14)),
            analysis_start=(datetime.now() + relativedelta(days=7)),
            decision_metrics=[
                ExperimentsCreateExperimentV2RequestDataAttributesDecisionMetricsItems(
                    is_primary=True,
                    metric_id=EXPERIMENT_METRIC_DATA_ID,
                ),
            ],
            experiment_inclusion_end=(datetime.now() + relativedelta(days=7)),
            experiment_inclusion_start=(datetime.now() + relativedelta(days=1)),
            holdout_type=ExperimentsHoldoutFilterType.SELECTIVE,
            uses_datadog_feature_flags=True,
            name="holdout-14bb9543f523edde",
            subject_type_id=EXPERIMENT_SUBJECT_TYPE_DATA_ID,
            traffic_allocation=0.05,
        ),
        type=ExperimentsHoldoutV2DTODataType.HOLDOUTS,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = ExperimentsApi(api_client)
    response = api_instance.create_holdout(body=body)

    print(response)
