"""
Update holdout analysis plan returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.experiments_api import ExperimentsApi
from datadog_api_client.v2.model.experiments_analysis_plan_write_v2_request_data_type import (
    ExperimentsAnalysisPlanWriteV2RequestDataType,
)
from datadog_api_client.v2.model.experiments_holdout_analysis_plan_v2_attributes import (
    ExperimentsHoldoutAnalysisPlanV2Attributes,
)
from datadog_api_client.v2.model.experiments_holdout_analysis_plan_v2_request import (
    ExperimentsHoldoutAnalysisPlanV2Request,
)
from datadog_api_client.v2.model.experiments_holdout_analysis_plan_v2_request_data import (
    ExperimentsHoldoutAnalysisPlanV2RequestData,
)

# there is a valid "holdout" in the system
HOLDOUT_DATA_ID = environ["HOLDOUT_DATA_ID"]

body = ExperimentsHoldoutAnalysisPlanV2Request(
    data=ExperimentsHoldoutAnalysisPlanV2RequestData(
        attributes=ExperimentsHoldoutAnalysisPlanV2Attributes(
            confidence_level=0.9,
            is_cuped_enabled=True,
        ),
        id=HOLDOUT_DATA_ID,
        type=ExperimentsAnalysisPlanWriteV2RequestDataType.ANALYSIS_PLANS,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = ExperimentsApi(api_client)
    response = api_instance.update_holdout_analysis_plan(holdout_id=HOLDOUT_DATA_ID, body=body)

    print(response)
