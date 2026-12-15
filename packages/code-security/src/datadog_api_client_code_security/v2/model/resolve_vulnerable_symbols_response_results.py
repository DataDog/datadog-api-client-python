# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_code_security.v2.model.resolve_vulnerable_symbols_response_results_vulnerable_symbols import (
        ResolveVulnerableSymbolsResponseResultsVulnerableSymbols,
    )


class ResolveVulnerableSymbolsResponseResults(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_code_security.v2.model.resolve_vulnerable_symbols_response_results_vulnerable_symbols import (
            ResolveVulnerableSymbolsResponseResultsVulnerableSymbols,
        )

        return {
            "purl": (str,),
            "vulnerable_symbols": ([ResolveVulnerableSymbolsResponseResultsVulnerableSymbols],),
        }

    attribute_map = {
        "purl": "purl",
        "vulnerable_symbols": "vulnerable_symbols",
    }

    def __init__(
        self_,
        purl: Union[str, UnsetType] = unset,
        vulnerable_symbols: Union[List[ResolveVulnerableSymbolsResponseResultsVulnerableSymbols], UnsetType] = unset,
        **kwargs,
    ):
        """
        The result of resolving vulnerable symbols for a specific package, identified by its PURL.

        :param purl: The Package URL (PURL) uniquely identifying the package for which vulnerable symbols are resolved.
        :type purl: str, optional

        :param vulnerable_symbols: The list of vulnerable symbol groups found in this package, organized by advisory.
        :type vulnerable_symbols: [ResolveVulnerableSymbolsResponseResultsVulnerableSymbols], optional
        """
        if purl is not unset:
            kwargs["purl"] = purl
        if vulnerable_symbols is not unset:
            kwargs["vulnerable_symbols"] = vulnerable_symbols
        super().__init__(kwargs)
