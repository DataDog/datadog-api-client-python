# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_code_security.v2.model.ast_node import AstNode


class GetAstResponseDataAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_code_security.v2.model.ast_node import AstNode

        return {
            "result": (AstNode,),
        }

    attribute_map = {
        "result": "result",
    }

    def __init__(self_, result: AstNode, **kwargs):
        """
        The attributes of the get-AST response, containing the parsed abstract syntax tree.

        :param result: A node in the abstract syntax tree of the parsed source code.
        :type result: AstNode
        """
        super().__init__(kwargs)

        self_.result = result
