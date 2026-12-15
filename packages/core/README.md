# datadog_api_client_core

This package is the runtime core of the Datadog Python client packages: configuration, authentication, HTTP, retries,
compression, servers, errors, pagination and serialization. Each client package requires it; install it together with
the packages of the APIs you use.

## Requirements

Building and using the API client packages requires [Python 3.10+](https://www.python.org/downloads/).

## Usage

```python
from datadog_api_client_core import ApiClient, Configuration

configuration = Configuration()
with ApiClient(configuration) as api_client:
    ...
```

Pass `api_client` to the API classes of a client package's `v1` or `v2` namespace.

### Authentication

By default the packages use the `DD_API_KEY` and `DD_APP_KEY` environment variables to authenticate against the
Datadog API. To provide your own set of credentials, set some keys on the configuration:

```python
configuration.api_key["apiKeyAuth"] = "<API KEY>"
configuration.api_key["appKeyAuth"] = "<APPLICATION KEY>"
```

### Unstable Endpoints

The client packages include access to Datadog API endpoints while they are in an unstable state and may undergo
breaking changes. An extra configuration step is required to enable these endpoints:

```python
configuration.unstable_operations["<OperationName>"] = True
```

where `<OperationName>` is the name of the method used to interact with that endpoint. The key
`"<APIVersion>.<OperationName>"`, where `<APIVersion>` is `v1` or `v2`, enables only that version's operation.
`unstable_operations` records any key, so a mistyped key isn't reported until the call fails with
`Unstable operation '<OperationName>' is disabled`.

### Changing Server

When talking to a different server, like the `eu` instance, change the `server_variables` on your configuration object:

```python
configuration.server_variables["site"] = "datadoghq.eu"
```

The `DD_SITE` environment variable sets it too.

#### Changing Server on operations

Some operations use servers of their own, which their client package supplies. To choose another of them, or to change
their variables, set an entry keyed by the operation's method name:

```python
configuration.server_operation_index["<OperationName>"] = 1
configuration.server_operation_variables["<OperationName>"] = {"site": "datadoghq.eu"}
```

Setting `host` on the configuration sends every operation to that host.

### User-Agent

Each request sends `datadog-api-client-python/<package>/<version>` before `api_client.user_agent`, which defaults to
`core/<core version> (python <version>; os <os>; arch <arch>)`. Replacing `user_agent` keeps the package token.

### Disable compressed payloads

If you want to disable GZIP compressed responses, set the `compress` flag
on your configuration object:

```python
configuration.compress = False
```

### Enable requests logging

If you want to enable requests logging, set the `debug` flag on your configuration object:

```python
configuration.debug = True
```

### Enable retry

If you want to enable retry when getting status code `429` rate-limited, set `enable_retry` to `True`

```python
configuration.enable_retry = True
```

The default max retry is `3`, you can change it with `max_retries`

```python
configuration.max_retries = 5
```

You can provide a custom retry policy by passing a `urllib3.util.Retry` instance to the configuration. When a custom
retry policy is provided, it takes precedence over the `enable_retry`, `retry_backoff_factor`, and `max_retries`
settings.

```python
import urllib3

configuration = Configuration(retry_policy=urllib3.util.Retry(total=5, status_forcelist=[429, 500, 502, 503, 504]))
```

### Configure proxy

You can configure the client to use proxy by setting the `proxy` key on configuration object:

```python
configuration.proxy = "http://127.0.0.1:80"
```

### Threads support

You can run API calls in a thread by using `ThreadedApiClient` in place of `ApiClient`. API calls will then
return a `AsyncResult` instance on which you can call `get` to retrieve the result.

### Asyncio support

The packages support asynchronous operations when using `AsyncApiClient` for the transport. When that client is used,
the API methods return coroutines that you can wait for.

To make async support available, install the extra `async` qualifiers: `pip install datadog-api-client-core[async]`.

### Pagination

Several listing operations have a `<OperationName>_with_pagination` method that yields every item available, fetching
the pages as needed.

## Generated-code surface

These symbols are used by the generated client packages. They keep backward compatibility within a major version of
this package, and `package_user_agent` isn't meant for direct use:

- `api_client.ApiClient`, `api_client.AsyncApiClient`, `api_client.Endpoint` (with its settings, including
  `"unstable"` and `"user_agent"`, and the shapes of `params_map` and `headers_map`) and
  `api_client.package_user_agent`;
- `configuration.Configuration`;
- `exceptions.OpenApiException`, `ApiAttributeError`, `ApiTypeError`, `ApiValueError`, `ApiKeyError` and
  `ApiException`;
- from `model_utils`: `ModelNormal`, `ModelComposed`, `ModelSimple`, `cached_property`, `ApiTypeError`, `date`,
  `datetime`, `file_type`, `none_type`, `unset`, `UnsetType`, `UUID`, `set_attribute_from_path` and `get_attribute_from_path`.

## Next to datadog-api-client

This package and `datadog-api-client` can be installed in one environment. They are separate modules with separate
classes: an `ApiClient` or a model of `datadog_api_client` isn't supported by the client packages. Two process-wide
settings are shared, as between two configurations of `datadog_api_client`: the `debug` setter changes
`http.client.HTTPConnection.debuglevel`, and both configure the `urllib3` logger. This package logs to the
`datadog_api_client_core` logger.

## Author

support@datadoghq.com
