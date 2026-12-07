# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AwsDeviceFarmAwsDeviceFarmApiClient](aws_device_farm_aws_device_farm_api/client.py)

<details>
<summary><code>def create_device_pool(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateDevicePoolErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a device pool.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.create_device_pool(XAmzTarget.DEVICE_FARM_20150623_CREATE_DEVICE_POOL)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDevicePoolErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.create_device_pool(XAmzTarget.DEVICE_FARM_20150623_CREATE_DEVICE_POOL)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDevicePoolErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [CreateDevicePoolErrorBody](aws_device_farm_aws_device_farm_api/errors/create_device_pool_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateDevicePoolErrorBody](aws_device_farm_aws_device_farm_api/errors/create_device_pool_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_instance_profile(x_amz_target: XAmzTargetCreateInstanceProfileOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateInstanceProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a profile that can be applied to one or more private fleet device instances.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.create_instance_profile(
    XAmzTargetCreateInstanceProfile.DEVICE_FARM_20150623_CREATE_INSTANCE_PROFILE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateInstanceProfileErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.create_instance_profile(
    XAmzTargetCreateInstanceProfile.DEVICE_FARM_20150623_CREATE_INSTANCE_PROFILE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateInstanceProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateInstanceProfileOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_create_instance_profile.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [CreateInstanceProfileErrorBody](aws_device_farm_aws_device_farm_api/errors/create_instance_profile_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateInstanceProfileErrorBody](aws_device_farm_aws_device_farm_api/errors/create_instance_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_network_profile(x_amz_target: XAmzTargetCreateNetworkProfileOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateNetworkProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a network profile.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.create_network_profile(
    XAmzTargetCreateNetworkProfile.DEVICE_FARM_20150623_CREATE_NETWORK_PROFILE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateNetworkProfileErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.create_network_profile(
    XAmzTargetCreateNetworkProfile.DEVICE_FARM_20150623_CREATE_NETWORK_PROFILE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateNetworkProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateNetworkProfileOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_create_network_profile.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [CreateNetworkProfileErrorBody](aws_device_farm_aws_device_farm_api/errors/create_network_profile_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateNetworkProfileErrorBody](aws_device_farm_aws_device_farm_api/errors/create_network_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_project(x_amz_target: XAmzTargetCreateProjectOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateProjectErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a project.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.create_project(XAmzTargetCreateProject.DEVICE_FARM_20150623_CREATE_PROJECT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProjectErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.create_project(
    XAmzTargetCreateProject.DEVICE_FARM_20150623_CREATE_PROJECT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProjectErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateProjectOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_create_project.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [CreateProjectErrorBody](aws_device_farm_aws_device_farm_api/errors/create_project_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateProjectErrorBody](aws_device_farm_aws_device_farm_api/errors/create_project_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_remote_access_session(x_amz_target: XAmzTargetCreateRemoteAccessSessionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateRemoteAccessSessionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Specifies and starts a remote access session.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.create_remote_access_session(
    XAmzTargetCreateRemoteAccessSession.DEVICE_FARM_20150623_CREATE_REMOTE_ACCESS_SESSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRemoteAccessSessionErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.create_remote_access_session(
    XAmzTargetCreateRemoteAccessSession.DEVICE_FARM_20150623_CREATE_REMOTE_ACCESS_SESSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRemoteAccessSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateRemoteAccessSessionOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_create_remote_access_session.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [CreateRemoteAccessSessionErrorBody](aws_device_farm_aws_device_farm_api/errors/create_remote_access_session_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateRemoteAccessSessionErrorBody](aws_device_farm_aws_device_farm_api/errors/create_remote_access_session_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_test_grid_project(x_amz_target: XAmzTargetCreateTestGridProjectOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateTestGridProjectErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a Selenium testing project. Projects are used to track TestGridSession instances.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.create_test_grid_project(
    XAmzTargetCreateTestGridProject.DEVICE_FARM_20150623_CREATE_TEST_GRID_PROJECT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTestGridProjectErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.create_test_grid_project(
    XAmzTargetCreateTestGridProject.DEVICE_FARM_20150623_CREATE_TEST_GRID_PROJECT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTestGridProjectErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateTestGridProjectOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_create_test_grid_project.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [CreateTestGridProjectErrorBody](aws_device_farm_aws_device_farm_api/errors/create_test_grid_project_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateTestGridProjectErrorBody](aws_device_farm_aws_device_farm_api/errors/create_test_grid_project_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_test_grid_url(x_amz_target: XAmzTargetCreateTestGridUrlOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateTestGridUrlErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a signed, short-term URL that can be passed to a Selenium RemoteWebDriver constructor.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.create_test_grid_url(
    XAmzTargetCreateTestGridUrl.DEVICE_FARM_20150623_CREATE_TEST_GRID_URL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTestGridUrlErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.create_test_grid_url(
    XAmzTargetCreateTestGridUrl.DEVICE_FARM_20150623_CREATE_TEST_GRID_URL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTestGridUrlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateTestGridUrlOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_create_test_grid_url.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [CreateTestGridUrlErrorBody](aws_device_farm_aws_device_farm_api/errors/create_test_grid_url_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateTestGridUrlErrorBody](aws_device_farm_aws_device_farm_api/errors/create_test_grid_url_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_upload(x_amz_target: XAmzTargetCreateUploadOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateUploadErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Uploads an app or test scripts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.create_upload(XAmzTargetCreateUpload.DEVICE_FARM_20150623_CREATE_UPLOAD)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateUploadErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.create_upload(XAmzTargetCreateUpload.DEVICE_FARM_20150623_CREATE_UPLOAD)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateUploadErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateUploadOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_create_upload.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [CreateUploadErrorBody](aws_device_farm_aws_device_farm_api/errors/create_upload_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateUploadErrorBody](aws_device_farm_aws_device_farm_api/errors/create_upload_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_vpce_configuration(x_amz_target: XAmzTargetCreateVpceConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateVpceConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a configuration record in Device Farm for your Amazon Virtual Private Cloud (VPC) endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.create_vpce_configuration(
    XAmzTargetCreateVpceConfiguration.DEVICE_FARM_20150623_CREATE_VPCE_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateVpceConfigurationErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.create_vpce_configuration(
    XAmzTargetCreateVpceConfiguration.DEVICE_FARM_20150623_CREATE_VPCE_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateVpceConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateVpceConfigurationOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_create_vpce_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [CreateVpceConfigurationErrorBody](aws_device_farm_aws_device_farm_api/errors/create_vpce_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateVpceConfigurationErrorBody](aws_device_farm_aws_device_farm_api/errors/create_vpce_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_device_pool(x_amz_target: XAmzTargetDeleteDevicePoolOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDevicePoolErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a device pool given the pool ARN. Does not allow deletion of curated pools owned by the system.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.delete_device_pool(XAmzTargetDeleteDevicePool.DEVICE_FARM_20150623_DELETE_DEVICE_POOL)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDevicePoolErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.delete_device_pool(
    XAmzTargetDeleteDevicePool.DEVICE_FARM_20150623_DELETE_DEVICE_POOL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDevicePoolErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteDevicePoolOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_delete_device_pool.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [DeleteDevicePoolErrorBody](aws_device_farm_aws_device_farm_api/errors/delete_device_pool_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDevicePoolErrorBody](aws_device_farm_aws_device_farm_api/errors/delete_device_pool_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_instance_profile(x_amz_target: XAmzTargetDeleteInstanceProfileOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteInstanceProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a profile that can be applied to one or more private device instances.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.delete_instance_profile(
    XAmzTargetDeleteInstanceProfile.DEVICE_FARM_20150623_DELETE_INSTANCE_PROFILE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteInstanceProfileErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.delete_instance_profile(
    XAmzTargetDeleteInstanceProfile.DEVICE_FARM_20150623_DELETE_INSTANCE_PROFILE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteInstanceProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteInstanceProfileOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_delete_instance_profile.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [DeleteInstanceProfileErrorBody](aws_device_farm_aws_device_farm_api/errors/delete_instance_profile_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteInstanceProfileErrorBody](aws_device_farm_aws_device_farm_api/errors/delete_instance_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_network_profile(x_amz_target: XAmzTargetDeleteNetworkProfileOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteNetworkProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a network profile.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.delete_network_profile(
    XAmzTargetDeleteNetworkProfile.DEVICE_FARM_20150623_DELETE_NETWORK_PROFILE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteNetworkProfileErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.delete_network_profile(
    XAmzTargetDeleteNetworkProfile.DEVICE_FARM_20150623_DELETE_NETWORK_PROFILE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteNetworkProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteNetworkProfileOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_delete_network_profile.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [DeleteNetworkProfileErrorBody](aws_device_farm_aws_device_farm_api/errors/delete_network_profile_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteNetworkProfileErrorBody](aws_device_farm_aws_device_farm_api/errors/delete_network_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_project(x_amz_target: XAmzTargetDeleteProjectOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteProjectErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an AWS Device Farm project, given the project ARN. You cannot delete a project if it has an active run or session. You cannot undo this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.delete_project(XAmzTargetDeleteProject.DEVICE_FARM_20150623_DELETE_PROJECT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteProjectErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.delete_project(
    XAmzTargetDeleteProject.DEVICE_FARM_20150623_DELETE_PROJECT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteProjectErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteProjectOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_delete_project.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [DeleteProjectErrorBody](aws_device_farm_aws_device_farm_api/errors/delete_project_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteProjectErrorBody](aws_device_farm_aws_device_farm_api/errors/delete_project_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_remote_access_session(x_amz_target: XAmzTargetDeleteRemoteAccessSessionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteRemoteAccessSessionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a completed remote access session and its results. You cannot delete a remote access session if it is still active. You cannot undo this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.delete_remote_access_session(
    XAmzTargetDeleteRemoteAccessSession.DEVICE_FARM_20150623_DELETE_REMOTE_ACCESS_SESSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRemoteAccessSessionErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.delete_remote_access_session(
    XAmzTargetDeleteRemoteAccessSession.DEVICE_FARM_20150623_DELETE_REMOTE_ACCESS_SESSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRemoteAccessSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteRemoteAccessSessionOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_delete_remote_access_session.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [DeleteRemoteAccessSessionErrorBody](aws_device_farm_aws_device_farm_api/errors/delete_remote_access_session_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteRemoteAccessSessionErrorBody](aws_device_farm_aws_device_farm_api/errors/delete_remote_access_session_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_run(x_amz_target: XAmzTargetDeleteRunOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteRunErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the run, given the run ARN. You cannot delete a run if it is still active. You cannot undo this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.delete_run(XAmzTargetDeleteRun.DEVICE_FARM_20150623_DELETE_RUN)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRunErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.delete_run(XAmzTargetDeleteRun.DEVICE_FARM_20150623_DELETE_RUN)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRunErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteRunOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_delete_run.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [DeleteRunErrorBody](aws_device_farm_aws_device_farm_api/errors/delete_run_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteRunErrorBody](aws_device_farm_aws_device_farm_api/errors/delete_run_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_test_grid_project(x_amz_target: XAmzTargetDeleteTestGridProjectOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteTestGridProjectErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a Selenium testing project and all content generated under it. You cannot delete a project if it has active sessions. You cannot undo this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.delete_test_grid_project(
    XAmzTargetDeleteTestGridProject.DEVICE_FARM_20150623_DELETE_TEST_GRID_PROJECT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTestGridProjectErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.delete_test_grid_project(
    XAmzTargetDeleteTestGridProject.DEVICE_FARM_20150623_DELETE_TEST_GRID_PROJECT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTestGridProjectErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteTestGridProjectOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_delete_test_grid_project.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [DeleteTestGridProjectErrorBody](aws_device_farm_aws_device_farm_api/errors/delete_test_grid_project_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteTestGridProjectErrorBody](aws_device_farm_aws_device_farm_api/errors/delete_test_grid_project_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_upload(x_amz_target: XAmzTargetDeleteUploadOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteUploadErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an upload given the upload ARN.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.delete_upload(XAmzTargetDeleteUpload.DEVICE_FARM_20150623_DELETE_UPLOAD)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteUploadErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.delete_upload(XAmzTargetDeleteUpload.DEVICE_FARM_20150623_DELETE_UPLOAD)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteUploadErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteUploadOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_delete_upload.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [DeleteUploadErrorBody](aws_device_farm_aws_device_farm_api/errors/delete_upload_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteUploadErrorBody](aws_device_farm_aws_device_farm_api/errors/delete_upload_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_vpce_configuration(x_amz_target: XAmzTargetDeleteVpceConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteVpceConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a configuration for your Amazon Virtual Private Cloud (VPC) endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.delete_vpce_configuration(
    XAmzTargetDeleteVpceConfiguration.DEVICE_FARM_20150623_DELETE_VPCE_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteVpceConfigurationErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.delete_vpce_configuration(
    XAmzTargetDeleteVpceConfiguration.DEVICE_FARM_20150623_DELETE_VPCE_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteVpceConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteVpceConfigurationOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_delete_vpce_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [DeleteVpceConfigurationErrorBody](aws_device_farm_aws_device_farm_api/errors/delete_vpce_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteVpceConfigurationErrorBody](aws_device_farm_aws_device_farm_api/errors/delete_vpce_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_account_settings(x_amz_target: XAmzTargetGetAccountSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetAccountSettingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the number of unmetered iOS or unmetered Android devices that have been purchased by the account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.get_account_settings(
    XAmzTargetGetAccountSettings.DEVICE_FARM_20150623_GET_ACCOUNT_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccountSettingsErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.get_account_settings(
    XAmzTargetGetAccountSettings.DEVICE_FARM_20150623_GET_ACCOUNT_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccountSettingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetAccountSettingsOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_get_account_settings.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [GetAccountSettingsErrorBody](aws_device_farm_aws_device_farm_api/errors/get_account_settings_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetAccountSettingsErrorBody](aws_device_farm_aws_device_farm_api/errors/get_account_settings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_device(x_amz_target: XAmzTargetGetDeviceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetDeviceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a unique device type.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.get_device(XAmzTargetGetDevice.DEVICE_FARM_20150623_GET_DEVICE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeviceErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.get_device(XAmzTargetGetDevice.DEVICE_FARM_20150623_GET_DEVICE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeviceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDeviceOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_get_device.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [GetDeviceErrorBody](aws_device_farm_aws_device_farm_api/errors/get_device_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetDeviceErrorBody](aws_device_farm_aws_device_farm_api/errors/get_device_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_device_instance(x_amz_target: XAmzTargetGetDeviceInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetDeviceInstanceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a device instance that belongs to a private device fleet.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.get_device_instance(
    XAmzTargetGetDeviceInstance.DEVICE_FARM_20150623_GET_DEVICE_INSTANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeviceInstanceErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.get_device_instance(
    XAmzTargetGetDeviceInstance.DEVICE_FARM_20150623_GET_DEVICE_INSTANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeviceInstanceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDeviceInstanceOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_get_device_instance.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [GetDeviceInstanceErrorBody](aws_device_farm_aws_device_farm_api/errors/get_device_instance_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetDeviceInstanceErrorBody](aws_device_farm_aws_device_farm_api/errors/get_device_instance_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_device_pool(x_amz_target: XAmzTargetGetDevicePoolOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetDevicePoolErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a device pool.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.get_device_pool(XAmzTargetGetDevicePool.DEVICE_FARM_20150623_GET_DEVICE_POOL)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDevicePoolErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.get_device_pool(
    XAmzTargetGetDevicePool.DEVICE_FARM_20150623_GET_DEVICE_POOL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDevicePoolErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDevicePoolOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_get_device_pool.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [GetDevicePoolErrorBody](aws_device_farm_aws_device_farm_api/errors/get_device_pool_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetDevicePoolErrorBody](aws_device_farm_aws_device_farm_api/errors/get_device_pool_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_device_pool_compatibility(x_amz_target: XAmzTargetGetDevicePoolCompatibilityOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetDevicePoolCompatibilityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about compatibility with a device pool.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.get_device_pool_compatibility(
    XAmzTargetGetDevicePoolCompatibility.DEVICE_FARM_20150623_GET_DEVICE_POOL_COMPATIBILITY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDevicePoolCompatibilityErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.get_device_pool_compatibility(
    XAmzTargetGetDevicePoolCompatibility.DEVICE_FARM_20150623_GET_DEVICE_POOL_COMPATIBILITY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDevicePoolCompatibilityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDevicePoolCompatibilityOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_get_device_pool_compatibility.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [GetDevicePoolCompatibilityErrorBody](aws_device_farm_aws_device_farm_api/errors/get_device_pool_compatibility_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetDevicePoolCompatibilityErrorBody](aws_device_farm_aws_device_farm_api/errors/get_device_pool_compatibility_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_instance_profile(x_amz_target: XAmzTargetGetInstanceProfileOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetInstanceProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the specified instance profile.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.get_instance_profile(
    XAmzTargetGetInstanceProfile.DEVICE_FARM_20150623_GET_INSTANCE_PROFILE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInstanceProfileErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.get_instance_profile(
    XAmzTargetGetInstanceProfile.DEVICE_FARM_20150623_GET_INSTANCE_PROFILE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInstanceProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetInstanceProfileOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_get_instance_profile.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [GetInstanceProfileErrorBody](aws_device_farm_aws_device_farm_api/errors/get_instance_profile_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetInstanceProfileErrorBody](aws_device_farm_aws_device_farm_api/errors/get_instance_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_job(x_amz_target: XAmzTargetGetJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.get_job(XAmzTargetGetJob.DEVICE_FARM_20150623_GET_JOB)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetJobErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.get_job(XAmzTargetGetJob.DEVICE_FARM_20150623_GET_JOB)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetJobOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_get_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [GetJobErrorBody](aws_device_farm_aws_device_farm_api/errors/get_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetJobErrorBody](aws_device_farm_aws_device_farm_api/errors/get_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_network_profile(x_amz_target: XAmzTargetGetNetworkProfileOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetNetworkProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a network profile.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.get_network_profile(
    XAmzTargetGetNetworkProfile.DEVICE_FARM_20150623_GET_NETWORK_PROFILE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNetworkProfileErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.get_network_profile(
    XAmzTargetGetNetworkProfile.DEVICE_FARM_20150623_GET_NETWORK_PROFILE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNetworkProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetNetworkProfileOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_get_network_profile.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [GetNetworkProfileErrorBody](aws_device_farm_aws_device_farm_api/errors/get_network_profile_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetNetworkProfileErrorBody](aws_device_farm_aws_device_farm_api/errors/get_network_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_offering_status(x_amz_target: XAmzTargetGetOfferingStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetOfferingStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the current status and future status of all offerings purchased by an AWS account. The response indicates how many offerings are currently available and the offerings that will be available in the next period. The API returns a NotEligible error if the user is not permitted to invoke the operation. If you must be able to invoke this operation, contact aws-devicefarm-support@amazon.com.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.get_offering_status(
    XAmzTargetGetOfferingStatus.DEVICE_FARM_20150623_GET_OFFERING_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOfferingStatusErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.get_offering_status(
    XAmzTargetGetOfferingStatus.DEVICE_FARM_20150623_GET_OFFERING_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOfferingStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetOfferingStatusOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_get_offering_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [GetOfferingStatusErrorBody](aws_device_farm_aws_device_farm_api/errors/get_offering_status_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetOfferingStatusErrorBody](aws_device_farm_aws_device_farm_api/errors/get_offering_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_project(x_amz_target: XAmzTargetGetProjectOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetProjectErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a project.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.get_project(XAmzTargetGetProject.DEVICE_FARM_20150623_GET_PROJECT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProjectErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.get_project(XAmzTargetGetProject.DEVICE_FARM_20150623_GET_PROJECT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProjectErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetProjectOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_get_project.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [GetProjectErrorBody](aws_device_farm_aws_device_farm_api/errors/get_project_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetProjectErrorBody](aws_device_farm_aws_device_farm_api/errors/get_project_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_remote_access_session(x_amz_target: XAmzTargetGetRemoteAccessSessionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetRemoteAccessSessionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a link to a currently running remote access session.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.get_remote_access_session(
    XAmzTargetGetRemoteAccessSession.DEVICE_FARM_20150623_GET_REMOTE_ACCESS_SESSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRemoteAccessSessionErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.get_remote_access_session(
    XAmzTargetGetRemoteAccessSession.DEVICE_FARM_20150623_GET_REMOTE_ACCESS_SESSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRemoteAccessSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetRemoteAccessSessionOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_get_remote_access_session.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [GetRemoteAccessSessionErrorBody](aws_device_farm_aws_device_farm_api/errors/get_remote_access_session_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetRemoteAccessSessionErrorBody](aws_device_farm_aws_device_farm_api/errors/get_remote_access_session_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_run(x_amz_target: XAmzTargetGetRunOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetRunErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a run.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.get_run(XAmzTargetGetRun.DEVICE_FARM_20150623_GET_RUN)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRunErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.get_run(XAmzTargetGetRun.DEVICE_FARM_20150623_GET_RUN)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRunErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetRunOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_get_run.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [GetRunErrorBody](aws_device_farm_aws_device_farm_api/errors/get_run_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetRunErrorBody](aws_device_farm_aws_device_farm_api/errors/get_run_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_suite(x_amz_target: XAmzTargetGetSuiteOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetSuiteErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a suite.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.get_suite(XAmzTargetGetSuite.DEVICE_FARM_20150623_GET_SUITE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSuiteErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.get_suite(XAmzTargetGetSuite.DEVICE_FARM_20150623_GET_SUITE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSuiteErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetSuiteOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_get_suite.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [GetSuiteErrorBody](aws_device_farm_aws_device_farm_api/errors/get_suite_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetSuiteErrorBody](aws_device_farm_aws_device_farm_api/errors/get_suite_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_test(x_amz_target: XAmzTargetGetTestOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetTestErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a test.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.get_test(XAmzTargetGetTest.DEVICE_FARM_20150623_GET_TEST)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTestErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.get_test(XAmzTargetGetTest.DEVICE_FARM_20150623_GET_TEST)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetTestOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_get_test.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [GetTestErrorBody](aws_device_farm_aws_device_farm_api/errors/get_test_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetTestErrorBody](aws_device_farm_aws_device_farm_api/errors/get_test_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_test_grid_project(x_amz_target: XAmzTargetGetTestGridProjectOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetTestGridProjectErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a Selenium testing project.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.get_test_grid_project(
    XAmzTargetGetTestGridProject.DEVICE_FARM_20150623_GET_TEST_GRID_PROJECT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTestGridProjectErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.get_test_grid_project(
    XAmzTargetGetTestGridProject.DEVICE_FARM_20150623_GET_TEST_GRID_PROJECT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTestGridProjectErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetTestGridProjectOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_get_test_grid_project.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [GetTestGridProjectErrorBody](aws_device_farm_aws_device_farm_api/errors/get_test_grid_project_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetTestGridProjectErrorBody](aws_device_farm_aws_device_farm_api/errors/get_test_grid_project_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_test_grid_session(x_amz_target: XAmzTargetGetTestGridSessionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetTestGridSessionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A session is an instance of a browser created through a RemoteWebDriver with the URL from CreateTestGridUrlResult. You can use the following to look up sessions: The session ARN. The project ARN and a session ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.get_test_grid_session(
    XAmzTargetGetTestGridSession.DEVICE_FARM_20150623_GET_TEST_GRID_SESSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTestGridSessionErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.get_test_grid_session(
    XAmzTargetGetTestGridSession.DEVICE_FARM_20150623_GET_TEST_GRID_SESSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTestGridSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetTestGridSessionOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_get_test_grid_session.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [GetTestGridSessionErrorBody](aws_device_farm_aws_device_farm_api/errors/get_test_grid_session_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetTestGridSessionErrorBody](aws_device_farm_aws_device_farm_api/errors/get_test_grid_session_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_upload(x_amz_target: XAmzTargetGetUploadOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetUploadErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about an upload.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.get_upload(XAmzTargetGetUpload.DEVICE_FARM_20150623_GET_UPLOAD)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUploadErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.get_upload(XAmzTargetGetUpload.DEVICE_FARM_20150623_GET_UPLOAD)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUploadErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetUploadOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_get_upload.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [GetUploadErrorBody](aws_device_farm_aws_device_farm_api/errors/get_upload_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetUploadErrorBody](aws_device_farm_aws_device_farm_api/errors/get_upload_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_vpce_configuration(x_amz_target: XAmzTargetGetVpceConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetVpceConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the configuration settings for your Amazon Virtual Private Cloud (VPC) endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.get_vpce_configuration(
    XAmzTargetGetVpceConfiguration.DEVICE_FARM_20150623_GET_VPCE_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetVpceConfigurationErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.get_vpce_configuration(
    XAmzTargetGetVpceConfiguration.DEVICE_FARM_20150623_GET_VPCE_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetVpceConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetVpceConfigurationOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_get_vpce_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [GetVpceConfigurationErrorBody](aws_device_farm_aws_device_farm_api/errors/get_vpce_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetVpceConfigurationErrorBody](aws_device_farm_aws_device_farm_api/errors/get_vpce_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def install_to_remote_access_session(x_amz_target: XAmzTargetInstallToRemoteAccessSessionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, InstallToRemoteAccessSessionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Installs an application to the device in a remote access session. For Android applications, the file must be in .apk format. For iOS applications, the file must be in .ipa format.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.install_to_remote_access_session(
    XAmzTargetInstallToRemoteAccessSession.DEVICE_FARM_20150623_INSTALL_TO_REMOTE_ACCESS_SESSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type InstallToRemoteAccessSessionErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.install_to_remote_access_session(
    XAmzTargetInstallToRemoteAccessSession.DEVICE_FARM_20150623_INSTALL_TO_REMOTE_ACCESS_SESSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type InstallToRemoteAccessSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetInstallToRemoteAccessSessionOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_install_to_remote_access_session.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [InstallToRemoteAccessSessionErrorBody](aws_device_farm_aws_device_farm_api/errors/install_to_remote_access_session_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[InstallToRemoteAccessSessionErrorBody](aws_device_farm_aws_device_farm_api/errors/install_to_remote_access_session_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_artifacts(x_amz_target: XAmzTargetListArtifactsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListArtifactsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about artifacts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.list_artifacts(XAmzTargetListArtifacts.DEVICE_FARM_20150623_LIST_ARTIFACTS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListArtifactsErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.list_artifacts(
    XAmzTargetListArtifacts.DEVICE_FARM_20150623_LIST_ARTIFACTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListArtifactsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListArtifactsOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_artifacts.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [ListArtifactsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_artifacts_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListArtifactsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_artifacts_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_device_instances(x_amz_target: XAmzTargetListDeviceInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListDeviceInstancesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the private device instances associated with one or more AWS accounts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.list_device_instances(
    XAmzTargetListDeviceInstances.DEVICE_FARM_20150623_LIST_DEVICE_INSTANCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDeviceInstancesErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.list_device_instances(
    XAmzTargetListDeviceInstances.DEVICE_FARM_20150623_LIST_DEVICE_INSTANCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDeviceInstancesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListDeviceInstancesOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_device_instances.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [ListDeviceInstancesErrorBody](aws_device_farm_aws_device_farm_api/errors/list_device_instances_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListDeviceInstancesErrorBody](aws_device_farm_aws_device_farm_api/errors/list_device_instances_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_device_pools(x_amz_target: XAmzTargetListDevicePoolsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListDevicePoolsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about device pools.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.list_device_pools(XAmzTargetListDevicePools.DEVICE_FARM_20150623_LIST_DEVICE_POOLS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDevicePoolsErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.list_device_pools(
    XAmzTargetListDevicePools.DEVICE_FARM_20150623_LIST_DEVICE_POOLS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDevicePoolsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListDevicePoolsOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_device_pools.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [ListDevicePoolsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_device_pools_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListDevicePoolsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_device_pools_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_devices(x_amz_target: XAmzTargetListDevicesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListDevicesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about unique device types.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.list_devices(XAmzTargetListDevices.DEVICE_FARM_20150623_LIST_DEVICES)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDevicesErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.list_devices(XAmzTargetListDevices.DEVICE_FARM_20150623_LIST_DEVICES)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDevicesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListDevicesOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_devices.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [ListDevicesErrorBody](aws_device_farm_aws_device_farm_api/errors/list_devices_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListDevicesErrorBody](aws_device_farm_aws_device_farm_api/errors/list_devices_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_instance_profiles(x_amz_target: XAmzTargetListInstanceProfilesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListInstanceProfilesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about all the instance profiles in an AWS account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.list_instance_profiles(
    XAmzTargetListInstanceProfiles.DEVICE_FARM_20150623_LIST_INSTANCE_PROFILES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInstanceProfilesErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.list_instance_profiles(
    XAmzTargetListInstanceProfiles.DEVICE_FARM_20150623_LIST_INSTANCE_PROFILES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInstanceProfilesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListInstanceProfilesOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_instance_profiles.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [ListInstanceProfilesErrorBody](aws_device_farm_aws_device_farm_api/errors/list_instance_profiles_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListInstanceProfilesErrorBody](aws_device_farm_aws_device_farm_api/errors/list_instance_profiles_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_jobs(x_amz_target: XAmzTargetListJobsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListJobsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about jobs for a given test run.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.list_jobs(XAmzTargetListJobs.DEVICE_FARM_20150623_LIST_JOBS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListJobsErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.list_jobs(XAmzTargetListJobs.DEVICE_FARM_20150623_LIST_JOBS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListJobsOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_jobs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [ListJobsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_jobs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListJobsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_jobs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_network_profiles(x_amz_target: XAmzTargetListNetworkProfilesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListNetworkProfilesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the list of available network profiles.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.list_network_profiles(
    XAmzTargetListNetworkProfiles.DEVICE_FARM_20150623_LIST_NETWORK_PROFILES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListNetworkProfilesErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.list_network_profiles(
    XAmzTargetListNetworkProfiles.DEVICE_FARM_20150623_LIST_NETWORK_PROFILES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListNetworkProfilesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListNetworkProfilesOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_network_profiles.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [ListNetworkProfilesErrorBody](aws_device_farm_aws_device_farm_api/errors/list_network_profiles_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListNetworkProfilesErrorBody](aws_device_farm_aws_device_farm_api/errors/list_network_profiles_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_offering_promotions(x_amz_target: XAmzTargetListOfferingPromotionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListOfferingPromotionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of offering promotions. Each offering promotion record contains the ID and description of the promotion. The API returns a NotEligible error if the caller is not permitted to invoke the operation. Contact aws-devicefarm-support@amazon.com if you must be able to invoke this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.list_offering_promotions(
    XAmzTargetListOfferingPromotions.DEVICE_FARM_20150623_LIST_OFFERING_PROMOTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListOfferingPromotionsErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.list_offering_promotions(
    XAmzTargetListOfferingPromotions.DEVICE_FARM_20150623_LIST_OFFERING_PROMOTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListOfferingPromotionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListOfferingPromotionsOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_offering_promotions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [ListOfferingPromotionsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_offering_promotions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListOfferingPromotionsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_offering_promotions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_offering_transactions(x_amz_target: XAmzTargetListOfferingTransactionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListOfferingTransactionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of all historical purchases, renewals, and system renewal transactions for an AWS account. The list is paginated and ordered by a descending timestamp (most recent transactions are first). The API returns a NotEligible error if the user is not permitted to invoke the operation. If you must be able to invoke this operation, contact aws-devicefarm-support@amazon.com.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.list_offering_transactions(
    XAmzTargetListOfferingTransactions.DEVICE_FARM_20150623_LIST_OFFERING_TRANSACTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListOfferingTransactionsErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.list_offering_transactions(
    XAmzTargetListOfferingTransactions.DEVICE_FARM_20150623_LIST_OFFERING_TRANSACTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListOfferingTransactionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListOfferingTransactionsOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_offering_transactions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [ListOfferingTransactionsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_offering_transactions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListOfferingTransactionsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_offering_transactions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_offerings(x_amz_target: XAmzTargetListOfferingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListOfferingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of products or offerings that the user can manage through the API. Each offering record indicates the recurring price per unit and the frequency for that offering. The API returns a NotEligible error if the user is not permitted to invoke the operation. If you must be able to invoke this operation, contact aws-devicefarm-support@amazon.com.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.list_offerings(XAmzTargetListOfferings.DEVICE_FARM_20150623_LIST_OFFERINGS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListOfferingsErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.list_offerings(
    XAmzTargetListOfferings.DEVICE_FARM_20150623_LIST_OFFERINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListOfferingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListOfferingsOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_offerings.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [ListOfferingsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_offerings_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListOfferingsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_offerings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_projects(x_amz_target: XAmzTargetListProjectsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListProjectsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about projects.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.list_projects(XAmzTargetListProjects.DEVICE_FARM_20150623_LIST_PROJECTS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProjectsErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.list_projects(XAmzTargetListProjects.DEVICE_FARM_20150623_LIST_PROJECTS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProjectsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListProjectsOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_projects.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [ListProjectsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_projects_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListProjectsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_projects_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_remote_access_sessions(x_amz_target: XAmzTargetListRemoteAccessSessionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListRemoteAccessSessionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of all currently running remote access sessions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.list_remote_access_sessions(
    XAmzTargetListRemoteAccessSessions.DEVICE_FARM_20150623_LIST_REMOTE_ACCESS_SESSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRemoteAccessSessionsErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.list_remote_access_sessions(
    XAmzTargetListRemoteAccessSessions.DEVICE_FARM_20150623_LIST_REMOTE_ACCESS_SESSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRemoteAccessSessionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListRemoteAccessSessionsOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_remote_access_sessions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [ListRemoteAccessSessionsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_remote_access_sessions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListRemoteAccessSessionsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_remote_access_sessions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_runs(x_amz_target: XAmzTargetListRunsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListRunsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about runs, given an AWS Device Farm project ARN.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.list_runs(XAmzTargetListRuns.DEVICE_FARM_20150623_LIST_RUNS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRunsErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.list_runs(XAmzTargetListRuns.DEVICE_FARM_20150623_LIST_RUNS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRunsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListRunsOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_runs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [ListRunsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_runs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListRunsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_runs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_samples(x_amz_target: XAmzTargetListSamplesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListSamplesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about samples, given an AWS Device Farm job ARN. Device Farm does not support performance data samples during test executions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.list_samples(XAmzTargetListSamples.DEVICE_FARM_20150623_LIST_SAMPLES)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSamplesErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.list_samples(XAmzTargetListSamples.DEVICE_FARM_20150623_LIST_SAMPLES)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSamplesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListSamplesOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_samples.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [ListSamplesErrorBody](aws_device_farm_aws_device_farm_api/errors/list_samples_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListSamplesErrorBody](aws_device_farm_aws_device_farm_api/errors/list_samples_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_suites(x_amz_target: XAmzTargetListSuitesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListSuitesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about test suites for a given job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.list_suites(XAmzTargetListSuites.DEVICE_FARM_20150623_LIST_SUITES)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSuitesErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.list_suites(XAmzTargetListSuites.DEVICE_FARM_20150623_LIST_SUITES)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSuitesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListSuitesOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_suites.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [ListSuitesErrorBody](aws_device_farm_aws_device_farm_api/errors/list_suites_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListSuitesErrorBody](aws_device_farm_aws_device_farm_api/errors/list_suites_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List the tags for an AWS Device Farm resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.DEVICE_FARM_20150623_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.DEVICE_FARM_20150623_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTagsForResourceOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_tags_for_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [ListTagsForResourceErrorBody](aws_device_farm_aws_device_farm_api/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](aws_device_farm_aws_device_farm_api/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_test_grid_projects(x_amz_target: XAmzTargetListTestGridProjectsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTestGridProjectsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of all Selenium testing projects in your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.list_test_grid_projects(
    XAmzTargetListTestGridProjects.DEVICE_FARM_20150623_LIST_TEST_GRID_PROJECTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTestGridProjectsErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.list_test_grid_projects(
    XAmzTargetListTestGridProjects.DEVICE_FARM_20150623_LIST_TEST_GRID_PROJECTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTestGridProjectsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTestGridProjectsOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_test_grid_projects.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [ListTestGridProjectsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_test_grid_projects_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTestGridProjectsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_test_grid_projects_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_test_grid_session_actions(x_amz_target: XAmzTargetListTestGridSessionActionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTestGridSessionActionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of the actions taken in a TestGridSession.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.list_test_grid_session_actions(
    XAmzTargetListTestGridSessionActions.DEVICE_FARM_20150623_LIST_TEST_GRID_SESSION_ACTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTestGridSessionActionsErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.list_test_grid_session_actions(
    XAmzTargetListTestGridSessionActions.DEVICE_FARM_20150623_LIST_TEST_GRID_SESSION_ACTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTestGridSessionActionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTestGridSessionActionsOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_test_grid_session_actions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [ListTestGridSessionActionsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_test_grid_session_actions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTestGridSessionActionsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_test_grid_session_actions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_test_grid_session_artifacts(x_amz_target: XAmzTargetListTestGridSessionArtifactsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTestGridSessionArtifactsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of artifacts created during the session.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.list_test_grid_session_artifacts(
    XAmzTargetListTestGridSessionArtifacts.DEVICE_FARM_20150623_LIST_TEST_GRID_SESSION_ARTIFACTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTestGridSessionArtifactsErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.list_test_grid_session_artifacts(
    XAmzTargetListTestGridSessionArtifacts.DEVICE_FARM_20150623_LIST_TEST_GRID_SESSION_ARTIFACTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTestGridSessionArtifactsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTestGridSessionArtifactsOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_test_grid_session_artifacts.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [ListTestGridSessionArtifactsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_test_grid_session_artifacts_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTestGridSessionArtifactsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_test_grid_session_artifacts_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_test_grid_sessions(x_amz_target: XAmzTargetListTestGridSessionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTestGridSessionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of sessions for a TestGridProject.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.list_test_grid_sessions(
    XAmzTargetListTestGridSessions.DEVICE_FARM_20150623_LIST_TEST_GRID_SESSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTestGridSessionsErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.list_test_grid_sessions(
    XAmzTargetListTestGridSessions.DEVICE_FARM_20150623_LIST_TEST_GRID_SESSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTestGridSessionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTestGridSessionsOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_test_grid_sessions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [ListTestGridSessionsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_test_grid_sessions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTestGridSessionsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_test_grid_sessions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tests(x_amz_target: XAmzTargetListTestsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTestsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about tests in a given test suite.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.list_tests(XAmzTargetListTests.DEVICE_FARM_20150623_LIST_TESTS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTestsErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.list_tests(XAmzTargetListTests.DEVICE_FARM_20150623_LIST_TESTS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTestsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTestsOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_tests.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [ListTestsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_tests_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTestsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_tests_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_unique_problems(x_amz_target: XAmzTargetListUniqueProblemsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListUniqueProblemsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about unique problems, such as exceptions or crashes. Unique problems are defined as a single instance of an error across a run, job, or suite. For example, if a call in your application consistently raises an exception (OutOfBoundsException in MyActivity.java:386), ListUniqueProblems returns a single entry instead of many individual entries for that exception.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.list_unique_problems(
    XAmzTargetListUniqueProblems.DEVICE_FARM_20150623_LIST_UNIQUE_PROBLEMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListUniqueProblemsErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.list_unique_problems(
    XAmzTargetListUniqueProblems.DEVICE_FARM_20150623_LIST_UNIQUE_PROBLEMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListUniqueProblemsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListUniqueProblemsOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_unique_problems.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [ListUniqueProblemsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_unique_problems_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListUniqueProblemsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_unique_problems_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_uploads(x_amz_target: XAmzTargetListUploadsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListUploadsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about uploads, given an AWS Device Farm project ARN.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.list_uploads(XAmzTargetListUploads.DEVICE_FARM_20150623_LIST_UPLOADS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListUploadsErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.list_uploads(XAmzTargetListUploads.DEVICE_FARM_20150623_LIST_UPLOADS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListUploadsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListUploadsOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_uploads.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [ListUploadsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_uploads_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListUploadsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_uploads_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_vpce_configurations(x_amz_target: XAmzTargetListVpceConfigurationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListVpceConfigurationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about all Amazon Virtual Private Cloud (VPC) endpoint configurations in the AWS account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.list_vpce_configurations(
    XAmzTargetListVpceConfigurations.DEVICE_FARM_20150623_LIST_VPCE_CONFIGURATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListVpceConfigurationsErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.list_vpce_configurations(
    XAmzTargetListVpceConfigurations.DEVICE_FARM_20150623_LIST_VPCE_CONFIGURATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListVpceConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListVpceConfigurationsOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_vpce_configurations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [ListVpceConfigurationsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_vpce_configurations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListVpceConfigurationsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_vpce_configurations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def purchase_offering(x_amz_target: XAmzTargetPurchaseOfferingOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PurchaseOfferingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Immediately purchases offerings for an AWS account. Offerings renew with the latest total purchased quantity for an offering, unless the renewal was overridden. The API returns a NotEligible error if the user is not permitted to invoke the operation. If you must be able to invoke this operation, contact aws-devicefarm-support@amazon.com.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.purchase_offering(XAmzTargetPurchaseOffering.DEVICE_FARM_20150623_PURCHASE_OFFERING)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PurchaseOfferingErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.purchase_offering(
    XAmzTargetPurchaseOffering.DEVICE_FARM_20150623_PURCHASE_OFFERING
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PurchaseOfferingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPurchaseOfferingOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_purchase_offering.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [PurchaseOfferingErrorBody](aws_device_farm_aws_device_farm_api/errors/purchase_offering_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PurchaseOfferingErrorBody](aws_device_farm_aws_device_farm_api/errors/purchase_offering_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def renew_offering(x_amz_target: XAmzTargetRenewOfferingOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RenewOfferingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Explicitly sets the quantity of devices to renew for an offering, starting from the effectiveDate of the next period. The API returns a NotEligible error if the user is not permitted to invoke the operation. If you must be able to invoke this operation, contact aws-devicefarm-support@amazon.com.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.renew_offering(XAmzTargetRenewOffering.DEVICE_FARM_20150623_RENEW_OFFERING)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RenewOfferingErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.renew_offering(
    XAmzTargetRenewOffering.DEVICE_FARM_20150623_RENEW_OFFERING
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RenewOfferingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRenewOfferingOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_renew_offering.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [RenewOfferingErrorBody](aws_device_farm_aws_device_farm_api/errors/renew_offering_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RenewOfferingErrorBody](aws_device_farm_aws_device_farm_api/errors/renew_offering_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def schedule_run(x_amz_target: XAmzTargetScheduleRunOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ScheduleRunErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Schedules a run.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.schedule_run(XAmzTargetScheduleRun.DEVICE_FARM_20150623_SCHEDULE_RUN)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ScheduleRunErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.schedule_run(XAmzTargetScheduleRun.DEVICE_FARM_20150623_SCHEDULE_RUN)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ScheduleRunErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetScheduleRunOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_schedule_run.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [ScheduleRunErrorBody](aws_device_farm_aws_device_farm_api/errors/schedule_run_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ScheduleRunErrorBody](aws_device_farm_aws_device_farm_api/errors/schedule_run_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_job(x_amz_target: XAmzTargetStopJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Initiates a stop request for the current job. AWS Device Farm immediately stops the job on the device where tests have not started. You are not billed for this device. On the device where tests have started, setup suite and teardown suite tests run to completion on the device. You are billed for setup, teardown, and any tests that were in progress or already completed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.stop_job(XAmzTargetStopJob.DEVICE_FARM_20150623_STOP_JOB)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopJobErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.stop_job(XAmzTargetStopJob.DEVICE_FARM_20150623_STOP_JOB)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopJobOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_stop_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [StopJobErrorBody](aws_device_farm_aws_device_farm_api/errors/stop_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopJobErrorBody](aws_device_farm_aws_device_farm_api/errors/stop_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_remote_access_session(x_amz_target: XAmzTargetStopRemoteAccessSessionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopRemoteAccessSessionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Ends a specified remote access session.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.stop_remote_access_session(
    XAmzTargetStopRemoteAccessSession.DEVICE_FARM_20150623_STOP_REMOTE_ACCESS_SESSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopRemoteAccessSessionErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.stop_remote_access_session(
    XAmzTargetStopRemoteAccessSession.DEVICE_FARM_20150623_STOP_REMOTE_ACCESS_SESSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopRemoteAccessSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopRemoteAccessSessionOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_stop_remote_access_session.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [StopRemoteAccessSessionErrorBody](aws_device_farm_aws_device_farm_api/errors/stop_remote_access_session_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopRemoteAccessSessionErrorBody](aws_device_farm_aws_device_farm_api/errors/stop_remote_access_session_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_run(x_amz_target: XAmzTargetStopRunOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopRunErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Initiates a stop request for the current test run. AWS Device Farm immediately stops the run on devices where tests have not started. You are not billed for these devices. On devices where tests have started executing, setup suite and teardown suite tests run to completion on those devices. You are billed for setup, teardown, and any tests that were in progress or already completed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.stop_run(XAmzTargetStopRun.DEVICE_FARM_20150623_STOP_RUN)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopRunErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.stop_run(XAmzTargetStopRun.DEVICE_FARM_20150623_STOP_RUN)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopRunErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopRunOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_stop_run.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [StopRunErrorBody](aws_device_farm_aws_device_farm_api/errors/stop_run_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopRunErrorBody](aws_device_farm_aws_device_farm_api/errors/stop_run_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates the specified tags to a resource with the specified resourceArn. If existing tags on a resource are not specified in the request parameters, they are not changed. When a resource is deleted, the tags associated with that resource are also deleted.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.tag_resource(XAmzTargetTagResource.DEVICE_FARM_20150623_TAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.tag_resource(XAmzTargetTagResource.DEVICE_FARM_20150623_TAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [TagResourceErrorBody](aws_device_farm_aws_device_farm_api/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagResourceErrorBody](aws_device_farm_aws_device_farm_api/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified tags from a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.untag_resource(XAmzTargetUntagResource.DEVICE_FARM_20150623_UNTAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.untag_resource(
    XAmzTargetUntagResource.DEVICE_FARM_20150623_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [UntagResourceErrorBody](aws_device_farm_aws_device_farm_api/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](aws_device_farm_aws_device_farm_api/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_device_instance(x_amz_target: XAmzTargetUpdateDeviceInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateDeviceInstanceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates information about a private device instance.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.update_device_instance(
    XAmzTargetUpdateDeviceInstance.DEVICE_FARM_20150623_UPDATE_DEVICE_INSTANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDeviceInstanceErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.update_device_instance(
    XAmzTargetUpdateDeviceInstance.DEVICE_FARM_20150623_UPDATE_DEVICE_INSTANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDeviceInstanceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateDeviceInstanceOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_update_device_instance.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [UpdateDeviceInstanceErrorBody](aws_device_farm_aws_device_farm_api/errors/update_device_instance_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateDeviceInstanceErrorBody](aws_device_farm_aws_device_farm_api/errors/update_device_instance_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_device_pool(x_amz_target: XAmzTargetUpdateDevicePoolOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateDevicePoolErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the name, description, and rules in a device pool given the attributes and the pool ARN. Rule updates are all-or-nothing, meaning they can only be updated as a whole (or not at all).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.update_device_pool(XAmzTargetUpdateDevicePool.DEVICE_FARM_20150623_UPDATE_DEVICE_POOL)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDevicePoolErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.update_device_pool(
    XAmzTargetUpdateDevicePool.DEVICE_FARM_20150623_UPDATE_DEVICE_POOL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDevicePoolErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateDevicePoolOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_update_device_pool.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [UpdateDevicePoolErrorBody](aws_device_farm_aws_device_farm_api/errors/update_device_pool_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateDevicePoolErrorBody](aws_device_farm_aws_device_farm_api/errors/update_device_pool_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_instance_profile(x_amz_target: XAmzTargetUpdateInstanceProfileOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateInstanceProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates information about an existing private device instance profile.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.update_instance_profile(
    XAmzTargetUpdateInstanceProfile.DEVICE_FARM_20150623_UPDATE_INSTANCE_PROFILE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateInstanceProfileErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.update_instance_profile(
    XAmzTargetUpdateInstanceProfile.DEVICE_FARM_20150623_UPDATE_INSTANCE_PROFILE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateInstanceProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateInstanceProfileOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_update_instance_profile.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [UpdateInstanceProfileErrorBody](aws_device_farm_aws_device_farm_api/errors/update_instance_profile_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateInstanceProfileErrorBody](aws_device_farm_aws_device_farm_api/errors/update_instance_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_network_profile(x_amz_target: XAmzTargetUpdateNetworkProfileOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateNetworkProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the network profile.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.update_network_profile(
    XAmzTargetUpdateNetworkProfile.DEVICE_FARM_20150623_UPDATE_NETWORK_PROFILE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateNetworkProfileErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.update_network_profile(
    XAmzTargetUpdateNetworkProfile.DEVICE_FARM_20150623_UPDATE_NETWORK_PROFILE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateNetworkProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateNetworkProfileOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_update_network_profile.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [UpdateNetworkProfileErrorBody](aws_device_farm_aws_device_farm_api/errors/update_network_profile_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateNetworkProfileErrorBody](aws_device_farm_aws_device_farm_api/errors/update_network_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_project(x_amz_target: XAmzTargetUpdateProjectOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateProjectErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the specified project name, given the project ARN and a new name.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.update_project(XAmzTargetUpdateProject.DEVICE_FARM_20150623_UPDATE_PROJECT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProjectErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.update_project(
    XAmzTargetUpdateProject.DEVICE_FARM_20150623_UPDATE_PROJECT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProjectErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateProjectOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_update_project.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [UpdateProjectErrorBody](aws_device_farm_aws_device_farm_api/errors/update_project_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateProjectErrorBody](aws_device_farm_aws_device_farm_api/errors/update_project_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_test_grid_project(x_amz_target: XAmzTargetUpdateTestGridProjectOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateTestGridProjectErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Change details of a project.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.update_test_grid_project(
    XAmzTargetUpdateTestGridProject.DEVICE_FARM_20150623_UPDATE_TEST_GRID_PROJECT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTestGridProjectErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.update_test_grid_project(
    XAmzTargetUpdateTestGridProject.DEVICE_FARM_20150623_UPDATE_TEST_GRID_PROJECT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTestGridProjectErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateTestGridProjectOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_update_test_grid_project.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [UpdateTestGridProjectErrorBody](aws_device_farm_aws_device_farm_api/errors/update_test_grid_project_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateTestGridProjectErrorBody](aws_device_farm_aws_device_farm_api/errors/update_test_grid_project_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_upload(x_amz_target: XAmzTargetUpdateUploadOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateUploadErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an uploaded test spec.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.update_upload(XAmzTargetUpdateUpload.DEVICE_FARM_20150623_UPDATE_UPLOAD)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateUploadErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.update_upload(XAmzTargetUpdateUpload.DEVICE_FARM_20150623_UPDATE_UPLOAD)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateUploadErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateUploadOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_update_upload.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [UpdateUploadErrorBody](aws_device_farm_aws_device_farm_api/errors/update_upload_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateUploadErrorBody](aws_device_farm_aws_device_farm_api/errors/update_upload_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_vpce_configuration(x_amz_target: XAmzTargetUpdateVpceConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateVpceConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates information about an Amazon Virtual Private Cloud (VPC) endpoint configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.with_raw_response.update_vpce_configuration(
    XAmzTargetUpdateVpceConfiguration.DEVICE_FARM_20150623_UPDATE_VPCE_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateVpceConfigurationErrorBody
```

**Async**

```python
result = await async_client.with_raw_response.update_vpce_configuration(
    XAmzTargetUpdateVpceConfiguration.DEVICE_FARM_20150623_UPDATE_VPCE_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateVpceConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateVpceConfigurationOrStr](aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_update_vpce_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_device_farm_aws_device_farm_api/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_device_farm_aws_device_farm_api/core/results.py)&#91;None, [UpdateVpceConfigurationErrorBody](aws_device_farm_aws_device_farm_api/errors/update_vpce_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateVpceConfigurationErrorBody](aws_device_farm_aws_device_farm_api/errors/update_vpce_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |
| anything unmapped | <code>[RawError](aws_device_farm_aws_device_farm_api/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

