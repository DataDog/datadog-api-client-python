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
    from datadog_api_client.v2.model.gpu_benchmark_config_group_role import GpuBenchmarkConfigGroupRole
    from datadog_api_client.v2.model.gpu_benchmark_endpoint_config_setting import GpuBenchmarkEndpointConfigSetting


class GpuBenchmarkEndpointConfigGroup(ModelNormal):
    validations = {
        "block_size": {
            "inclusive_maximum": 2147483647,
        },
        "data_parallel": {
            "inclusive_maximum": 2147483647,
        },
        "expert_parallel": {
            "inclusive_maximum": 2147483647,
        },
        "gpu_model": {
            "max_length": 200,
        },
        "gpus_per_replica": {
            "inclusive_maximum": 2147483647,
        },
        "image": {
            "max_length": 512,
        },
        "instance_type": {
            "max_length": 200,
        },
        "kv_cache_dtype": {
            "max_length": 200,
        },
        "kv_offloading": {
            "max_length": 200,
        },
        "max_batched_tokens": {
            "inclusive_maximum": 2147483647,
        },
        "max_model_len": {
            "inclusive_maximum": 2147483647,
        },
        "max_num_seqs": {
            "inclusive_maximum": 2147483647,
        },
        "pipeline_parallel": {
            "inclusive_maximum": 2147483647,
        },
        "quantization": {
            "max_length": 200,
        },
        "replicas": {
            "inclusive_maximum": 2147483647,
        },
        "speculative_decoding": {
            "max_length": 200,
        },
        "tensor_parallel": {
            "inclusive_maximum": 2147483647,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_config_group_role import GpuBenchmarkConfigGroupRole
        from datadog_api_client.v2.model.gpu_benchmark_endpoint_config_setting import GpuBenchmarkEndpointConfigSetting

        return {
            "block_size": (int,),
            "data_parallel": (int,),
            "expert_parallel": (int,),
            "gpu_memory_utilization": (float,),
            "gpu_model": (str,),
            "gpus_per_replica": (int,),
            "image": (str,),
            "instance_type": (str,),
            "kv_cache_dtype": (str,),
            "kv_cache_size_tokens": (int,),
            "kv_offloading": (str,),
            "max_batched_tokens": (int,),
            "max_model_len": (int,),
            "max_num_seqs": (int,),
            "pipeline_parallel": (int,),
            "prefix_caching": (bool,),
            "quantization": (str,),
            "replicas": (int,),
            "role": (GpuBenchmarkConfigGroupRole,),
            "settings": ([GpuBenchmarkEndpointConfigSetting],),
            "speculative_decoding": (str,),
            "tensor_parallel": (int,),
        }

    attribute_map = {
        "block_size": "block_size",
        "data_parallel": "data_parallel",
        "expert_parallel": "expert_parallel",
        "gpu_memory_utilization": "gpu_memory_utilization",
        "gpu_model": "gpu_model",
        "gpus_per_replica": "gpus_per_replica",
        "image": "image",
        "instance_type": "instance_type",
        "kv_cache_dtype": "kv_cache_dtype",
        "kv_cache_size_tokens": "kv_cache_size_tokens",
        "kv_offloading": "kv_offloading",
        "max_batched_tokens": "max_batched_tokens",
        "max_model_len": "max_model_len",
        "max_num_seqs": "max_num_seqs",
        "pipeline_parallel": "pipeline_parallel",
        "prefix_caching": "prefix_caching",
        "quantization": "quantization",
        "replicas": "replicas",
        "role": "role",
        "settings": "settings",
        "speculative_decoding": "speculative_decoding",
        "tensor_parallel": "tensor_parallel",
    }

    def __init__(
        self_,
        role: GpuBenchmarkConfigGroupRole,
        settings: List[GpuBenchmarkEndpointConfigSetting],
        block_size: Union[int, UnsetType] = unset,
        data_parallel: Union[int, UnsetType] = unset,
        expert_parallel: Union[int, UnsetType] = unset,
        gpu_memory_utilization: Union[float, UnsetType] = unset,
        gpu_model: Union[str, UnsetType] = unset,
        gpus_per_replica: Union[int, UnsetType] = unset,
        image: Union[str, UnsetType] = unset,
        instance_type: Union[str, UnsetType] = unset,
        kv_cache_dtype: Union[str, UnsetType] = unset,
        kv_cache_size_tokens: Union[int, UnsetType] = unset,
        kv_offloading: Union[str, UnsetType] = unset,
        max_batched_tokens: Union[int, UnsetType] = unset,
        max_model_len: Union[int, UnsetType] = unset,
        max_num_seqs: Union[int, UnsetType] = unset,
        pipeline_parallel: Union[int, UnsetType] = unset,
        prefix_caching: Union[bool, UnsetType] = unset,
        quantization: Union[str, UnsetType] = unset,
        replicas: Union[int, UnsetType] = unset,
        speculative_decoding: Union[str, UnsetType] = unset,
        tensor_parallel: Union[int, UnsetType] = unset,
        **kwargs,
    ):
        """
        The endpoint's workers of one role, as declared: the fields of a captured group, with settings that take the configuration's source.

        :param block_size: KV cache block size, in tokens.
        :type block_size: int, optional

        :param data_parallel: Data parallel size.
        :type data_parallel: int, optional

        :param expert_parallel: Expert parallel size.
        :type expert_parallel: int, optional

        :param gpu_memory_utilization: Share of GPU memory the engine may use, from 0 to 1.
        :type gpu_memory_utilization: float, optional

        :param gpu_model: GPU model.
        :type gpu_model: str, optional

        :param gpus_per_replica: GPUs per replica.
        :type gpus_per_replica: int, optional

        :param image: Container image of the engine.
        :type image: str, optional

        :param instance_type: Cloud instance type.
        :type instance_type: str, optional

        :param kv_cache_dtype: Data type of the KV cache.
        :type kv_cache_dtype: str, optional

        :param kv_cache_size_tokens: KV cache capacity, in tokens.
        :type kv_cache_size_tokens: int, optional

        :param kv_offloading: KV cache offloading.
        :type kv_offloading: str, optional

        :param max_batched_tokens: Maximum number of tokens per batch.
        :type max_batched_tokens: int, optional

        :param max_model_len: Maximum model context length, in tokens.
        :type max_model_len: int, optional

        :param max_num_seqs: Maximum number of sequences per batch.
        :type max_num_seqs: int, optional

        :param pipeline_parallel: Pipeline parallel size.
        :type pipeline_parallel: int, optional

        :param prefix_caching: Whether prefix caching is on.
        :type prefix_caching: bool, optional

        :param quantization: Quantization of the weights.
        :type quantization: str, optional

        :param replicas: Number of replicas.
        :type replicas: int, optional

        :param role: Role of a group of workers of the deployment.
        :type role: GpuBenchmarkConfigGroupRole

        :param settings: Other settings of the endpoint, at most 512 across groups.
        :type settings: [GpuBenchmarkEndpointConfigSetting]

        :param speculative_decoding: Speculative decoding method.
        :type speculative_decoding: str, optional

        :param tensor_parallel: Tensor parallel size.
        :type tensor_parallel: int, optional
        """
        if block_size is not unset:
            kwargs["block_size"] = block_size
        if data_parallel is not unset:
            kwargs["data_parallel"] = data_parallel
        if expert_parallel is not unset:
            kwargs["expert_parallel"] = expert_parallel
        if gpu_memory_utilization is not unset:
            kwargs["gpu_memory_utilization"] = gpu_memory_utilization
        if gpu_model is not unset:
            kwargs["gpu_model"] = gpu_model
        if gpus_per_replica is not unset:
            kwargs["gpus_per_replica"] = gpus_per_replica
        if image is not unset:
            kwargs["image"] = image
        if instance_type is not unset:
            kwargs["instance_type"] = instance_type
        if kv_cache_dtype is not unset:
            kwargs["kv_cache_dtype"] = kv_cache_dtype
        if kv_cache_size_tokens is not unset:
            kwargs["kv_cache_size_tokens"] = kv_cache_size_tokens
        if kv_offloading is not unset:
            kwargs["kv_offloading"] = kv_offloading
        if max_batched_tokens is not unset:
            kwargs["max_batched_tokens"] = max_batched_tokens
        if max_model_len is not unset:
            kwargs["max_model_len"] = max_model_len
        if max_num_seqs is not unset:
            kwargs["max_num_seqs"] = max_num_seqs
        if pipeline_parallel is not unset:
            kwargs["pipeline_parallel"] = pipeline_parallel
        if prefix_caching is not unset:
            kwargs["prefix_caching"] = prefix_caching
        if quantization is not unset:
            kwargs["quantization"] = quantization
        if replicas is not unset:
            kwargs["replicas"] = replicas
        if speculative_decoding is not unset:
            kwargs["speculative_decoding"] = speculative_decoding
        if tensor_parallel is not unset:
            kwargs["tensor_parallel"] = tensor_parallel
        super().__init__(kwargs)

        self_.role = role
        self_.settings = settings
