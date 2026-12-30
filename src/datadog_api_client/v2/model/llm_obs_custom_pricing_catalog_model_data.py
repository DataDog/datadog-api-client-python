# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.llm_obs_custom_pricing_catalog_model_attributes import (
        LLMObsCustomPricingCatalogModelAttributes,
    )
    from datadog_api_client.v2.model.llm_obs_custom_pricing_catalog_model_type import (
        LLMObsCustomPricingCatalogModelType,
    )


class LLMObsCustomPricingCatalogModelData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.llm_obs_custom_pricing_catalog_model_attributes import (
            LLMObsCustomPricingCatalogModelAttributes,
        )
        from datadog_api_client.v2.model.llm_obs_custom_pricing_catalog_model_type import (
            LLMObsCustomPricingCatalogModelType,
        )

        return {
            "attributes": (LLMObsCustomPricingCatalogModelAttributes,),
            "id": (str,),
            "type": (LLMObsCustomPricingCatalogModelType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: LLMObsCustomPricingCatalogModelAttributes,
        id: str,
        type: LLMObsCustomPricingCatalogModelType,
        **kwargs,
    ):
        """
        A public catalog model.

        :param attributes: A public catalog model's rates, with the organization's rules that apply to it.
        :type attributes: LLMObsCustomPricingCatalogModelAttributes

        :param id: The catalog model ID, formatted as ``<provider_id>/<model_id>``.
        :type id: str

        :param type: Resource type of a custom pricing catalog model.
        :type type: LLMObsCustomPricingCatalogModelType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
