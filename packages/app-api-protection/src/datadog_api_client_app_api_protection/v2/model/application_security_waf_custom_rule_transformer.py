# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ApplicationSecurityWafCustomRuleTransformer(ModelSimple):
    """
    A WAF transformer applied to the inputs before the conditions are evaluated. `keys_only` and `values_only` select whether the conditions run on the keys or the values of the inputs.

    :param value: Must be one of ["keys_only", "values_only", "lowercase", "remove_nulls", "compress_whitespace", "normalize_path", "normalize_path_win", "url_decode", "url_decode_iis", "css_decode", "js_decode", "html_entity_decode", "base64_decode", "base64url_decode", "base64_encode", "shell_unescape", "url_basename", "url_path", "url_querystring", "remove_comments", "unicode_normalize"].
    :type value: str
    """

    allowed_values = {
        "keys_only",
        "values_only",
        "lowercase",
        "remove_nulls",
        "compress_whitespace",
        "normalize_path",
        "normalize_path_win",
        "url_decode",
        "url_decode_iis",
        "css_decode",
        "js_decode",
        "html_entity_decode",
        "base64_decode",
        "base64url_decode",
        "base64_encode",
        "shell_unescape",
        "url_basename",
        "url_path",
        "url_querystring",
        "remove_comments",
        "unicode_normalize",
    }
    KEYS_ONLY: ClassVar["ApplicationSecurityWafCustomRuleTransformer"]
    VALUES_ONLY: ClassVar["ApplicationSecurityWafCustomRuleTransformer"]
    LOWERCASE: ClassVar["ApplicationSecurityWafCustomRuleTransformer"]
    REMOVE_NULLS: ClassVar["ApplicationSecurityWafCustomRuleTransformer"]
    COMPRESS_WHITESPACE: ClassVar["ApplicationSecurityWafCustomRuleTransformer"]
    NORMALIZE_PATH: ClassVar["ApplicationSecurityWafCustomRuleTransformer"]
    NORMALIZE_PATH_WIN: ClassVar["ApplicationSecurityWafCustomRuleTransformer"]
    URL_DECODE: ClassVar["ApplicationSecurityWafCustomRuleTransformer"]
    URL_DECODE_IIS: ClassVar["ApplicationSecurityWafCustomRuleTransformer"]
    CSS_DECODE: ClassVar["ApplicationSecurityWafCustomRuleTransformer"]
    JS_DECODE: ClassVar["ApplicationSecurityWafCustomRuleTransformer"]
    HTML_ENTITY_DECODE: ClassVar["ApplicationSecurityWafCustomRuleTransformer"]
    BASE64_DECODE: ClassVar["ApplicationSecurityWafCustomRuleTransformer"]
    BASE64URL_DECODE: ClassVar["ApplicationSecurityWafCustomRuleTransformer"]
    BASE64_ENCODE: ClassVar["ApplicationSecurityWafCustomRuleTransformer"]
    SHELL_UNESCAPE: ClassVar["ApplicationSecurityWafCustomRuleTransformer"]
    URL_BASENAME: ClassVar["ApplicationSecurityWafCustomRuleTransformer"]
    URL_PATH: ClassVar["ApplicationSecurityWafCustomRuleTransformer"]
    URL_QUERYSTRING: ClassVar["ApplicationSecurityWafCustomRuleTransformer"]
    REMOVE_COMMENTS: ClassVar["ApplicationSecurityWafCustomRuleTransformer"]
    UNICODE_NORMALIZE: ClassVar["ApplicationSecurityWafCustomRuleTransformer"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ApplicationSecurityWafCustomRuleTransformer.KEYS_ONLY = ApplicationSecurityWafCustomRuleTransformer("keys_only")
ApplicationSecurityWafCustomRuleTransformer.VALUES_ONLY = ApplicationSecurityWafCustomRuleTransformer("values_only")
ApplicationSecurityWafCustomRuleTransformer.LOWERCASE = ApplicationSecurityWafCustomRuleTransformer("lowercase")
ApplicationSecurityWafCustomRuleTransformer.REMOVE_NULLS = ApplicationSecurityWafCustomRuleTransformer("remove_nulls")
ApplicationSecurityWafCustomRuleTransformer.COMPRESS_WHITESPACE = ApplicationSecurityWafCustomRuleTransformer(
    "compress_whitespace"
)
ApplicationSecurityWafCustomRuleTransformer.NORMALIZE_PATH = ApplicationSecurityWafCustomRuleTransformer(
    "normalize_path"
)
ApplicationSecurityWafCustomRuleTransformer.NORMALIZE_PATH_WIN = ApplicationSecurityWafCustomRuleTransformer(
    "normalize_path_win"
)
ApplicationSecurityWafCustomRuleTransformer.URL_DECODE = ApplicationSecurityWafCustomRuleTransformer("url_decode")
ApplicationSecurityWafCustomRuleTransformer.URL_DECODE_IIS = ApplicationSecurityWafCustomRuleTransformer(
    "url_decode_iis"
)
ApplicationSecurityWafCustomRuleTransformer.CSS_DECODE = ApplicationSecurityWafCustomRuleTransformer("css_decode")
ApplicationSecurityWafCustomRuleTransformer.JS_DECODE = ApplicationSecurityWafCustomRuleTransformer("js_decode")
ApplicationSecurityWafCustomRuleTransformer.HTML_ENTITY_DECODE = ApplicationSecurityWafCustomRuleTransformer(
    "html_entity_decode"
)
ApplicationSecurityWafCustomRuleTransformer.BASE64_DECODE = ApplicationSecurityWafCustomRuleTransformer("base64_decode")
ApplicationSecurityWafCustomRuleTransformer.BASE64URL_DECODE = ApplicationSecurityWafCustomRuleTransformer(
    "base64url_decode"
)
ApplicationSecurityWafCustomRuleTransformer.BASE64_ENCODE = ApplicationSecurityWafCustomRuleTransformer("base64_encode")
ApplicationSecurityWafCustomRuleTransformer.SHELL_UNESCAPE = ApplicationSecurityWafCustomRuleTransformer(
    "shell_unescape"
)
ApplicationSecurityWafCustomRuleTransformer.URL_BASENAME = ApplicationSecurityWafCustomRuleTransformer("url_basename")
ApplicationSecurityWafCustomRuleTransformer.URL_PATH = ApplicationSecurityWafCustomRuleTransformer("url_path")
ApplicationSecurityWafCustomRuleTransformer.URL_QUERYSTRING = ApplicationSecurityWafCustomRuleTransformer(
    "url_querystring"
)
ApplicationSecurityWafCustomRuleTransformer.REMOVE_COMMENTS = ApplicationSecurityWafCustomRuleTransformer(
    "remove_comments"
)
ApplicationSecurityWafCustomRuleTransformer.UNICODE_NORMALIZE = ApplicationSecurityWafCustomRuleTransformer(
    "unicode_normalize"
)
