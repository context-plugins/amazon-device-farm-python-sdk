# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AwsDeviceFarmAwsDeviceFarmApiClient](aws_device_farm_aws_device_farm_api/client.py)

<details>
<summary><code>def create_device_pool(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.create_device_pool(XAmzTarget.DEVICE_FARM_20150623_CREATE_DEVICE_POOL)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDevicePoolErrorBody
```

**Async**

```python
try:
    await async_client.create_device_pool(XAmzTarget.DEVICE_FARM_20150623_CREATE_DEVICE_POOL)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDevicePoolErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[CreateDevicePoolErrorBody](aws_device_farm_aws_device_farm_api/errors/create_device_pool_error.py)&#93;</code>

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
<summary><code>def create_instance_profile(x_amz_target: XAmzTargetCreateInstanceProfileOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.create_instance_profile(XAmzTargetCreateInstanceProfile.DEVICE_FARM_20150623_CREATE_INSTANCE_PROFILE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateInstanceProfileErrorBody
```

**Async**

```python
try:
    await async_client.create_instance_profile(
        XAmzTargetCreateInstanceProfile.DEVICE_FARM_20150623_CREATE_INSTANCE_PROFILE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateInstanceProfileErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[CreateInstanceProfileErrorBody](aws_device_farm_aws_device_farm_api/errors/create_instance_profile_error.py)&#93;</code>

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
<summary><code>def create_network_profile(x_amz_target: XAmzTargetCreateNetworkProfileOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.create_network_profile(XAmzTargetCreateNetworkProfile.DEVICE_FARM_20150623_CREATE_NETWORK_PROFILE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateNetworkProfileErrorBody
```

**Async**

```python
try:
    await async_client.create_network_profile(
        XAmzTargetCreateNetworkProfile.DEVICE_FARM_20150623_CREATE_NETWORK_PROFILE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateNetworkProfileErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[CreateNetworkProfileErrorBody](aws_device_farm_aws_device_farm_api/errors/create_network_profile_error.py)&#93;</code>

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
<summary><code>def create_project(x_amz_target: XAmzTargetCreateProjectOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.create_project(XAmzTargetCreateProject.DEVICE_FARM_20150623_CREATE_PROJECT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateProjectErrorBody
```

**Async**

```python
try:
    await async_client.create_project(XAmzTargetCreateProject.DEVICE_FARM_20150623_CREATE_PROJECT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateProjectErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[CreateProjectErrorBody](aws_device_farm_aws_device_farm_api/errors/create_project_error.py)&#93;</code>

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
<summary><code>def create_remote_access_session(x_amz_target: XAmzTargetCreateRemoteAccessSessionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.create_remote_access_session(
        XAmzTargetCreateRemoteAccessSession.DEVICE_FARM_20150623_CREATE_REMOTE_ACCESS_SESSION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateRemoteAccessSessionErrorBody
```

**Async**

```python
try:
    await async_client.create_remote_access_session(
        XAmzTargetCreateRemoteAccessSession.DEVICE_FARM_20150623_CREATE_REMOTE_ACCESS_SESSION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateRemoteAccessSessionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[CreateRemoteAccessSessionErrorBody](aws_device_farm_aws_device_farm_api/errors/create_remote_access_session_error.py)&#93;</code>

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
<summary><code>def create_test_grid_project(x_amz_target: XAmzTargetCreateTestGridProjectOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.create_test_grid_project(XAmzTargetCreateTestGridProject.DEVICE_FARM_20150623_CREATE_TEST_GRID_PROJECT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateTestGridProjectErrorBody
```

**Async**

```python
try:
    await async_client.create_test_grid_project(
        XAmzTargetCreateTestGridProject.DEVICE_FARM_20150623_CREATE_TEST_GRID_PROJECT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateTestGridProjectErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[CreateTestGridProjectErrorBody](aws_device_farm_aws_device_farm_api/errors/create_test_grid_project_error.py)&#93;</code>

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
<summary><code>def create_test_grid_url(x_amz_target: XAmzTargetCreateTestGridUrlOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.create_test_grid_url(XAmzTargetCreateTestGridUrl.DEVICE_FARM_20150623_CREATE_TEST_GRID_URL)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateTestGridUrlErrorBody
```

**Async**

```python
try:
    await async_client.create_test_grid_url(XAmzTargetCreateTestGridUrl.DEVICE_FARM_20150623_CREATE_TEST_GRID_URL)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateTestGridUrlErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[CreateTestGridUrlErrorBody](aws_device_farm_aws_device_farm_api/errors/create_test_grid_url_error.py)&#93;</code>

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
<summary><code>def create_upload(x_amz_target: XAmzTargetCreateUploadOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.create_upload(XAmzTargetCreateUpload.DEVICE_FARM_20150623_CREATE_UPLOAD)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateUploadErrorBody
```

**Async**

```python
try:
    await async_client.create_upload(XAmzTargetCreateUpload.DEVICE_FARM_20150623_CREATE_UPLOAD)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateUploadErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[CreateUploadErrorBody](aws_device_farm_aws_device_farm_api/errors/create_upload_error.py)&#93;</code>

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
<summary><code>def create_vpce_configuration(x_amz_target: XAmzTargetCreateVpceConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.create_vpce_configuration(XAmzTargetCreateVpceConfiguration.DEVICE_FARM_20150623_CREATE_VPCE_CONFIGURATION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateVpceConfigurationErrorBody
```

**Async**

```python
try:
    await async_client.create_vpce_configuration(
        XAmzTargetCreateVpceConfiguration.DEVICE_FARM_20150623_CREATE_VPCE_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateVpceConfigurationErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[CreateVpceConfigurationErrorBody](aws_device_farm_aws_device_farm_api/errors/create_vpce_configuration_error.py)&#93;</code>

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
<summary><code>def delete_device_pool(x_amz_target: XAmzTargetDeleteDevicePoolOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.delete_device_pool(XAmzTargetDeleteDevicePool.DEVICE_FARM_20150623_DELETE_DEVICE_POOL)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDevicePoolErrorBody
```

**Async**

```python
try:
    await async_client.delete_device_pool(XAmzTargetDeleteDevicePool.DEVICE_FARM_20150623_DELETE_DEVICE_POOL)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDevicePoolErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[DeleteDevicePoolErrorBody](aws_device_farm_aws_device_farm_api/errors/delete_device_pool_error.py)&#93;</code>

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
<summary><code>def delete_instance_profile(x_amz_target: XAmzTargetDeleteInstanceProfileOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.delete_instance_profile(XAmzTargetDeleteInstanceProfile.DEVICE_FARM_20150623_DELETE_INSTANCE_PROFILE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteInstanceProfileErrorBody
```

**Async**

```python
try:
    await async_client.delete_instance_profile(
        XAmzTargetDeleteInstanceProfile.DEVICE_FARM_20150623_DELETE_INSTANCE_PROFILE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteInstanceProfileErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[DeleteInstanceProfileErrorBody](aws_device_farm_aws_device_farm_api/errors/delete_instance_profile_error.py)&#93;</code>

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
<summary><code>def delete_network_profile(x_amz_target: XAmzTargetDeleteNetworkProfileOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.delete_network_profile(XAmzTargetDeleteNetworkProfile.DEVICE_FARM_20150623_DELETE_NETWORK_PROFILE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteNetworkProfileErrorBody
```

**Async**

```python
try:
    await async_client.delete_network_profile(
        XAmzTargetDeleteNetworkProfile.DEVICE_FARM_20150623_DELETE_NETWORK_PROFILE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteNetworkProfileErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[DeleteNetworkProfileErrorBody](aws_device_farm_aws_device_farm_api/errors/delete_network_profile_error.py)&#93;</code>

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
<summary><code>def delete_project(x_amz_target: XAmzTargetDeleteProjectOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.delete_project(XAmzTargetDeleteProject.DEVICE_FARM_20150623_DELETE_PROJECT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteProjectErrorBody
```

**Async**

```python
try:
    await async_client.delete_project(XAmzTargetDeleteProject.DEVICE_FARM_20150623_DELETE_PROJECT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteProjectErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[DeleteProjectErrorBody](aws_device_farm_aws_device_farm_api/errors/delete_project_error.py)&#93;</code>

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
<summary><code>def delete_remote_access_session(x_amz_target: XAmzTargetDeleteRemoteAccessSessionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.delete_remote_access_session(
        XAmzTargetDeleteRemoteAccessSession.DEVICE_FARM_20150623_DELETE_REMOTE_ACCESS_SESSION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRemoteAccessSessionErrorBody
```

**Async**

```python
try:
    await async_client.delete_remote_access_session(
        XAmzTargetDeleteRemoteAccessSession.DEVICE_FARM_20150623_DELETE_REMOTE_ACCESS_SESSION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRemoteAccessSessionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[DeleteRemoteAccessSessionErrorBody](aws_device_farm_aws_device_farm_api/errors/delete_remote_access_session_error.py)&#93;</code>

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
<summary><code>def delete_run(x_amz_target: XAmzTargetDeleteRunOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.delete_run(XAmzTargetDeleteRun.DEVICE_FARM_20150623_DELETE_RUN)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRunErrorBody
```

**Async**

```python
try:
    await async_client.delete_run(XAmzTargetDeleteRun.DEVICE_FARM_20150623_DELETE_RUN)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRunErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[DeleteRunErrorBody](aws_device_farm_aws_device_farm_api/errors/delete_run_error.py)&#93;</code>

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
<summary><code>def delete_test_grid_project(x_amz_target: XAmzTargetDeleteTestGridProjectOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.delete_test_grid_project(XAmzTargetDeleteTestGridProject.DEVICE_FARM_20150623_DELETE_TEST_GRID_PROJECT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteTestGridProjectErrorBody
```

**Async**

```python
try:
    await async_client.delete_test_grid_project(
        XAmzTargetDeleteTestGridProject.DEVICE_FARM_20150623_DELETE_TEST_GRID_PROJECT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteTestGridProjectErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[DeleteTestGridProjectErrorBody](aws_device_farm_aws_device_farm_api/errors/delete_test_grid_project_error.py)&#93;</code>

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
<summary><code>def delete_upload(x_amz_target: XAmzTargetDeleteUploadOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.delete_upload(XAmzTargetDeleteUpload.DEVICE_FARM_20150623_DELETE_UPLOAD)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteUploadErrorBody
```

**Async**

```python
try:
    await async_client.delete_upload(XAmzTargetDeleteUpload.DEVICE_FARM_20150623_DELETE_UPLOAD)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteUploadErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[DeleteUploadErrorBody](aws_device_farm_aws_device_farm_api/errors/delete_upload_error.py)&#93;</code>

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
<summary><code>def delete_vpce_configuration(x_amz_target: XAmzTargetDeleteVpceConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.delete_vpce_configuration(XAmzTargetDeleteVpceConfiguration.DEVICE_FARM_20150623_DELETE_VPCE_CONFIGURATION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteVpceConfigurationErrorBody
```

**Async**

```python
try:
    await async_client.delete_vpce_configuration(
        XAmzTargetDeleteVpceConfiguration.DEVICE_FARM_20150623_DELETE_VPCE_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteVpceConfigurationErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[DeleteVpceConfigurationErrorBody](aws_device_farm_aws_device_farm_api/errors/delete_vpce_configuration_error.py)&#93;</code>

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
<summary><code>def get_account_settings(x_amz_target: XAmzTargetGetAccountSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.get_account_settings(XAmzTargetGetAccountSettings.DEVICE_FARM_20150623_GET_ACCOUNT_SETTINGS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccountSettingsErrorBody
```

**Async**

```python
try:
    await async_client.get_account_settings(XAmzTargetGetAccountSettings.DEVICE_FARM_20150623_GET_ACCOUNT_SETTINGS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAccountSettingsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[GetAccountSettingsErrorBody](aws_device_farm_aws_device_farm_api/errors/get_account_settings_error.py)&#93;</code>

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
<summary><code>def get_device(x_amz_target: XAmzTargetGetDeviceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.get_device(XAmzTargetGetDevice.DEVICE_FARM_20150623_GET_DEVICE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDeviceErrorBody
```

**Async**

```python
try:
    await async_client.get_device(XAmzTargetGetDevice.DEVICE_FARM_20150623_GET_DEVICE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDeviceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[GetDeviceErrorBody](aws_device_farm_aws_device_farm_api/errors/get_device_error.py)&#93;</code>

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
<summary><code>def get_device_instance(x_amz_target: XAmzTargetGetDeviceInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.get_device_instance(XAmzTargetGetDeviceInstance.DEVICE_FARM_20150623_GET_DEVICE_INSTANCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDeviceInstanceErrorBody
```

**Async**

```python
try:
    await async_client.get_device_instance(XAmzTargetGetDeviceInstance.DEVICE_FARM_20150623_GET_DEVICE_INSTANCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDeviceInstanceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[GetDeviceInstanceErrorBody](aws_device_farm_aws_device_farm_api/errors/get_device_instance_error.py)&#93;</code>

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
<summary><code>def get_device_pool(x_amz_target: XAmzTargetGetDevicePoolOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.get_device_pool(XAmzTargetGetDevicePool.DEVICE_FARM_20150623_GET_DEVICE_POOL)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDevicePoolErrorBody
```

**Async**

```python
try:
    await async_client.get_device_pool(XAmzTargetGetDevicePool.DEVICE_FARM_20150623_GET_DEVICE_POOL)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDevicePoolErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[GetDevicePoolErrorBody](aws_device_farm_aws_device_farm_api/errors/get_device_pool_error.py)&#93;</code>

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
<summary><code>def get_device_pool_compatibility(x_amz_target: XAmzTargetGetDevicePoolCompatibilityOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.get_device_pool_compatibility(
        XAmzTargetGetDevicePoolCompatibility.DEVICE_FARM_20150623_GET_DEVICE_POOL_COMPATIBILITY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDevicePoolCompatibilityErrorBody
```

**Async**

```python
try:
    await async_client.get_device_pool_compatibility(
        XAmzTargetGetDevicePoolCompatibility.DEVICE_FARM_20150623_GET_DEVICE_POOL_COMPATIBILITY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDevicePoolCompatibilityErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[GetDevicePoolCompatibilityErrorBody](aws_device_farm_aws_device_farm_api/errors/get_device_pool_compatibility_error.py)&#93;</code>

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
<summary><code>def get_instance_profile(x_amz_target: XAmzTargetGetInstanceProfileOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.get_instance_profile(XAmzTargetGetInstanceProfile.DEVICE_FARM_20150623_GET_INSTANCE_PROFILE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetInstanceProfileErrorBody
```

**Async**

```python
try:
    await async_client.get_instance_profile(XAmzTargetGetInstanceProfile.DEVICE_FARM_20150623_GET_INSTANCE_PROFILE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetInstanceProfileErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[GetInstanceProfileErrorBody](aws_device_farm_aws_device_farm_api/errors/get_instance_profile_error.py)&#93;</code>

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
<summary><code>def get_job(x_amz_target: XAmzTargetGetJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.get_job(XAmzTargetGetJob.DEVICE_FARM_20150623_GET_JOB)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetJobErrorBody
```

**Async**

```python
try:
    await async_client.get_job(XAmzTargetGetJob.DEVICE_FARM_20150623_GET_JOB)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetJobErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[GetJobErrorBody](aws_device_farm_aws_device_farm_api/errors/get_job_error.py)&#93;</code>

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
<summary><code>def get_network_profile(x_amz_target: XAmzTargetGetNetworkProfileOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.get_network_profile(XAmzTargetGetNetworkProfile.DEVICE_FARM_20150623_GET_NETWORK_PROFILE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNetworkProfileErrorBody
```

**Async**

```python
try:
    await async_client.get_network_profile(XAmzTargetGetNetworkProfile.DEVICE_FARM_20150623_GET_NETWORK_PROFILE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNetworkProfileErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[GetNetworkProfileErrorBody](aws_device_farm_aws_device_farm_api/errors/get_network_profile_error.py)&#93;</code>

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
<summary><code>def get_offering_status(x_amz_target: XAmzTargetGetOfferingStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.get_offering_status(XAmzTargetGetOfferingStatus.DEVICE_FARM_20150623_GET_OFFERING_STATUS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetOfferingStatusErrorBody
```

**Async**

```python
try:
    await async_client.get_offering_status(XAmzTargetGetOfferingStatus.DEVICE_FARM_20150623_GET_OFFERING_STATUS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetOfferingStatusErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[GetOfferingStatusErrorBody](aws_device_farm_aws_device_farm_api/errors/get_offering_status_error.py)&#93;</code>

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
<summary><code>def get_project(x_amz_target: XAmzTargetGetProjectOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.get_project(XAmzTargetGetProject.DEVICE_FARM_20150623_GET_PROJECT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetProjectErrorBody
```

**Async**

```python
try:
    await async_client.get_project(XAmzTargetGetProject.DEVICE_FARM_20150623_GET_PROJECT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetProjectErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[GetProjectErrorBody](aws_device_farm_aws_device_farm_api/errors/get_project_error.py)&#93;</code>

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
<summary><code>def get_remote_access_session(x_amz_target: XAmzTargetGetRemoteAccessSessionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.get_remote_access_session(XAmzTargetGetRemoteAccessSession.DEVICE_FARM_20150623_GET_REMOTE_ACCESS_SESSION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRemoteAccessSessionErrorBody
```

**Async**

```python
try:
    await async_client.get_remote_access_session(
        XAmzTargetGetRemoteAccessSession.DEVICE_FARM_20150623_GET_REMOTE_ACCESS_SESSION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRemoteAccessSessionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[GetRemoteAccessSessionErrorBody](aws_device_farm_aws_device_farm_api/errors/get_remote_access_session_error.py)&#93;</code>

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
<summary><code>def get_run(x_amz_target: XAmzTargetGetRunOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.get_run(XAmzTargetGetRun.DEVICE_FARM_20150623_GET_RUN)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRunErrorBody
```

**Async**

```python
try:
    await async_client.get_run(XAmzTargetGetRun.DEVICE_FARM_20150623_GET_RUN)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRunErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[GetRunErrorBody](aws_device_farm_aws_device_farm_api/errors/get_run_error.py)&#93;</code>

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
<summary><code>def get_suite(x_amz_target: XAmzTargetGetSuiteOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.get_suite(XAmzTargetGetSuite.DEVICE_FARM_20150623_GET_SUITE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSuiteErrorBody
```

**Async**

```python
try:
    await async_client.get_suite(XAmzTargetGetSuite.DEVICE_FARM_20150623_GET_SUITE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSuiteErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[GetSuiteErrorBody](aws_device_farm_aws_device_farm_api/errors/get_suite_error.py)&#93;</code>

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
<summary><code>def get_test(x_amz_target: XAmzTargetGetTestOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.get_test(XAmzTargetGetTest.DEVICE_FARM_20150623_GET_TEST)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTestErrorBody
```

**Async**

```python
try:
    await async_client.get_test(XAmzTargetGetTest.DEVICE_FARM_20150623_GET_TEST)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTestErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[GetTestErrorBody](aws_device_farm_aws_device_farm_api/errors/get_test_error.py)&#93;</code>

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
<summary><code>def get_test_grid_project(x_amz_target: XAmzTargetGetTestGridProjectOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.get_test_grid_project(XAmzTargetGetTestGridProject.DEVICE_FARM_20150623_GET_TEST_GRID_PROJECT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTestGridProjectErrorBody
```

**Async**

```python
try:
    await async_client.get_test_grid_project(XAmzTargetGetTestGridProject.DEVICE_FARM_20150623_GET_TEST_GRID_PROJECT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTestGridProjectErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[GetTestGridProjectErrorBody](aws_device_farm_aws_device_farm_api/errors/get_test_grid_project_error.py)&#93;</code>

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
<summary><code>def get_test_grid_session(x_amz_target: XAmzTargetGetTestGridSessionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.get_test_grid_session(XAmzTargetGetTestGridSession.DEVICE_FARM_20150623_GET_TEST_GRID_SESSION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTestGridSessionErrorBody
```

**Async**

```python
try:
    await async_client.get_test_grid_session(XAmzTargetGetTestGridSession.DEVICE_FARM_20150623_GET_TEST_GRID_SESSION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTestGridSessionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[GetTestGridSessionErrorBody](aws_device_farm_aws_device_farm_api/errors/get_test_grid_session_error.py)&#93;</code>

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
<summary><code>def get_upload(x_amz_target: XAmzTargetGetUploadOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.get_upload(XAmzTargetGetUpload.DEVICE_FARM_20150623_GET_UPLOAD)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetUploadErrorBody
```

**Async**

```python
try:
    await async_client.get_upload(XAmzTargetGetUpload.DEVICE_FARM_20150623_GET_UPLOAD)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetUploadErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[GetUploadErrorBody](aws_device_farm_aws_device_farm_api/errors/get_upload_error.py)&#93;</code>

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
<summary><code>def get_vpce_configuration(x_amz_target: XAmzTargetGetVpceConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.get_vpce_configuration(XAmzTargetGetVpceConfiguration.DEVICE_FARM_20150623_GET_VPCE_CONFIGURATION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetVpceConfigurationErrorBody
```

**Async**

```python
try:
    await async_client.get_vpce_configuration(
        XAmzTargetGetVpceConfiguration.DEVICE_FARM_20150623_GET_VPCE_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetVpceConfigurationErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[GetVpceConfigurationErrorBody](aws_device_farm_aws_device_farm_api/errors/get_vpce_configuration_error.py)&#93;</code>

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
<summary><code>def install_to_remote_access_session(x_amz_target: XAmzTargetInstallToRemoteAccessSessionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.install_to_remote_access_session(
        XAmzTargetInstallToRemoteAccessSession.DEVICE_FARM_20150623_INSTALL_TO_REMOTE_ACCESS_SESSION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type InstallToRemoteAccessSessionErrorBody
```

**Async**

```python
try:
    await async_client.install_to_remote_access_session(
        XAmzTargetInstallToRemoteAccessSession.DEVICE_FARM_20150623_INSTALL_TO_REMOTE_ACCESS_SESSION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type InstallToRemoteAccessSessionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[InstallToRemoteAccessSessionErrorBody](aws_device_farm_aws_device_farm_api/errors/install_to_remote_access_session_error.py)&#93;</code>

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
<summary><code>def list_artifacts(x_amz_target: XAmzTargetListArtifactsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.list_artifacts(XAmzTargetListArtifacts.DEVICE_FARM_20150623_LIST_ARTIFACTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListArtifactsErrorBody
```

**Async**

```python
try:
    await async_client.list_artifacts(XAmzTargetListArtifacts.DEVICE_FARM_20150623_LIST_ARTIFACTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListArtifactsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[ListArtifactsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_artifacts_error.py)&#93;</code>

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
<summary><code>def list_device_instances(x_amz_target: XAmzTargetListDeviceInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.list_device_instances(XAmzTargetListDeviceInstances.DEVICE_FARM_20150623_LIST_DEVICE_INSTANCES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDeviceInstancesErrorBody
```

**Async**

```python
try:
    await async_client.list_device_instances(XAmzTargetListDeviceInstances.DEVICE_FARM_20150623_LIST_DEVICE_INSTANCES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDeviceInstancesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[ListDeviceInstancesErrorBody](aws_device_farm_aws_device_farm_api/errors/list_device_instances_error.py)&#93;</code>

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
<summary><code>def list_device_pools(x_amz_target: XAmzTargetListDevicePoolsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.list_device_pools(XAmzTargetListDevicePools.DEVICE_FARM_20150623_LIST_DEVICE_POOLS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDevicePoolsErrorBody
```

**Async**

```python
try:
    await async_client.list_device_pools(XAmzTargetListDevicePools.DEVICE_FARM_20150623_LIST_DEVICE_POOLS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDevicePoolsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[ListDevicePoolsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_device_pools_error.py)&#93;</code>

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
<summary><code>def list_devices(x_amz_target: XAmzTargetListDevicesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.list_devices(XAmzTargetListDevices.DEVICE_FARM_20150623_LIST_DEVICES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDevicesErrorBody
```

**Async**

```python
try:
    await async_client.list_devices(XAmzTargetListDevices.DEVICE_FARM_20150623_LIST_DEVICES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDevicesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[ListDevicesErrorBody](aws_device_farm_aws_device_farm_api/errors/list_devices_error.py)&#93;</code>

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
<summary><code>def list_instance_profiles(x_amz_target: XAmzTargetListInstanceProfilesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.list_instance_profiles(XAmzTargetListInstanceProfiles.DEVICE_FARM_20150623_LIST_INSTANCE_PROFILES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListInstanceProfilesErrorBody
```

**Async**

```python
try:
    await async_client.list_instance_profiles(
        XAmzTargetListInstanceProfiles.DEVICE_FARM_20150623_LIST_INSTANCE_PROFILES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListInstanceProfilesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[ListInstanceProfilesErrorBody](aws_device_farm_aws_device_farm_api/errors/list_instance_profiles_error.py)&#93;</code>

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
<summary><code>def list_jobs(x_amz_target: XAmzTargetListJobsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.list_jobs(XAmzTargetListJobs.DEVICE_FARM_20150623_LIST_JOBS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListJobsErrorBody
```

**Async**

```python
try:
    await async_client.list_jobs(XAmzTargetListJobs.DEVICE_FARM_20150623_LIST_JOBS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListJobsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[ListJobsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_jobs_error.py)&#93;</code>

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
<summary><code>def list_network_profiles(x_amz_target: XAmzTargetListNetworkProfilesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.list_network_profiles(XAmzTargetListNetworkProfiles.DEVICE_FARM_20150623_LIST_NETWORK_PROFILES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListNetworkProfilesErrorBody
```

**Async**

```python
try:
    await async_client.list_network_profiles(XAmzTargetListNetworkProfiles.DEVICE_FARM_20150623_LIST_NETWORK_PROFILES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListNetworkProfilesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[ListNetworkProfilesErrorBody](aws_device_farm_aws_device_farm_api/errors/list_network_profiles_error.py)&#93;</code>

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
<summary><code>def list_offering_promotions(x_amz_target: XAmzTargetListOfferingPromotionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.list_offering_promotions(XAmzTargetListOfferingPromotions.DEVICE_FARM_20150623_LIST_OFFERING_PROMOTIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListOfferingPromotionsErrorBody
```

**Async**

```python
try:
    await async_client.list_offering_promotions(
        XAmzTargetListOfferingPromotions.DEVICE_FARM_20150623_LIST_OFFERING_PROMOTIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListOfferingPromotionsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[ListOfferingPromotionsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_offering_promotions_error.py)&#93;</code>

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
<summary><code>def list_offering_transactions(x_amz_target: XAmzTargetListOfferingTransactionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.list_offering_transactions(
        XAmzTargetListOfferingTransactions.DEVICE_FARM_20150623_LIST_OFFERING_TRANSACTIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListOfferingTransactionsErrorBody
```

**Async**

```python
try:
    await async_client.list_offering_transactions(
        XAmzTargetListOfferingTransactions.DEVICE_FARM_20150623_LIST_OFFERING_TRANSACTIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListOfferingTransactionsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[ListOfferingTransactionsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_offering_transactions_error.py)&#93;</code>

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
<summary><code>def list_offerings(x_amz_target: XAmzTargetListOfferingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.list_offerings(XAmzTargetListOfferings.DEVICE_FARM_20150623_LIST_OFFERINGS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListOfferingsErrorBody
```

**Async**

```python
try:
    await async_client.list_offerings(XAmzTargetListOfferings.DEVICE_FARM_20150623_LIST_OFFERINGS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListOfferingsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[ListOfferingsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_offerings_error.py)&#93;</code>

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
<summary><code>def list_projects(x_amz_target: XAmzTargetListProjectsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.list_projects(XAmzTargetListProjects.DEVICE_FARM_20150623_LIST_PROJECTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListProjectsErrorBody
```

**Async**

```python
try:
    await async_client.list_projects(XAmzTargetListProjects.DEVICE_FARM_20150623_LIST_PROJECTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListProjectsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[ListProjectsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_projects_error.py)&#93;</code>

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
<summary><code>def list_remote_access_sessions(x_amz_target: XAmzTargetListRemoteAccessSessionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.list_remote_access_sessions(
        XAmzTargetListRemoteAccessSessions.DEVICE_FARM_20150623_LIST_REMOTE_ACCESS_SESSIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRemoteAccessSessionsErrorBody
```

**Async**

```python
try:
    await async_client.list_remote_access_sessions(
        XAmzTargetListRemoteAccessSessions.DEVICE_FARM_20150623_LIST_REMOTE_ACCESS_SESSIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRemoteAccessSessionsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[ListRemoteAccessSessionsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_remote_access_sessions_error.py)&#93;</code>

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
<summary><code>def list_runs(x_amz_target: XAmzTargetListRunsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.list_runs(XAmzTargetListRuns.DEVICE_FARM_20150623_LIST_RUNS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRunsErrorBody
```

**Async**

```python
try:
    await async_client.list_runs(XAmzTargetListRuns.DEVICE_FARM_20150623_LIST_RUNS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRunsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[ListRunsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_runs_error.py)&#93;</code>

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
<summary><code>def list_samples(x_amz_target: XAmzTargetListSamplesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.list_samples(XAmzTargetListSamples.DEVICE_FARM_20150623_LIST_SAMPLES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSamplesErrorBody
```

**Async**

```python
try:
    await async_client.list_samples(XAmzTargetListSamples.DEVICE_FARM_20150623_LIST_SAMPLES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSamplesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[ListSamplesErrorBody](aws_device_farm_aws_device_farm_api/errors/list_samples_error.py)&#93;</code>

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
<summary><code>def list_suites(x_amz_target: XAmzTargetListSuitesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.list_suites(XAmzTargetListSuites.DEVICE_FARM_20150623_LIST_SUITES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSuitesErrorBody
```

**Async**

```python
try:
    await async_client.list_suites(XAmzTargetListSuites.DEVICE_FARM_20150623_LIST_SUITES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSuitesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[ListSuitesErrorBody](aws_device_farm_aws_device_farm_api/errors/list_suites_error.py)&#93;</code>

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
<summary><code>def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.list_tags_for_resource(XAmzTargetListTagsForResource.DEVICE_FARM_20150623_LIST_TAGS_FOR_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

**Async**

```python
try:
    await async_client.list_tags_for_resource(XAmzTargetListTagsForResource.DEVICE_FARM_20150623_LIST_TAGS_FOR_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[ListTagsForResourceErrorBody](aws_device_farm_aws_device_farm_api/errors/list_tags_for_resource_error.py)&#93;</code>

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
<summary><code>def list_test_grid_projects(x_amz_target: XAmzTargetListTestGridProjectsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.list_test_grid_projects(XAmzTargetListTestGridProjects.DEVICE_FARM_20150623_LIST_TEST_GRID_PROJECTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTestGridProjectsErrorBody
```

**Async**

```python
try:
    await async_client.list_test_grid_projects(
        XAmzTargetListTestGridProjects.DEVICE_FARM_20150623_LIST_TEST_GRID_PROJECTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTestGridProjectsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[ListTestGridProjectsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_test_grid_projects_error.py)&#93;</code>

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
<summary><code>def list_test_grid_session_actions(x_amz_target: XAmzTargetListTestGridSessionActionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.list_test_grid_session_actions(
        XAmzTargetListTestGridSessionActions.DEVICE_FARM_20150623_LIST_TEST_GRID_SESSION_ACTIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTestGridSessionActionsErrorBody
```

**Async**

```python
try:
    await async_client.list_test_grid_session_actions(
        XAmzTargetListTestGridSessionActions.DEVICE_FARM_20150623_LIST_TEST_GRID_SESSION_ACTIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTestGridSessionActionsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[ListTestGridSessionActionsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_test_grid_session_actions_error.py)&#93;</code>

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
<summary><code>def list_test_grid_session_artifacts(x_amz_target: XAmzTargetListTestGridSessionArtifactsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.list_test_grid_session_artifacts(
        XAmzTargetListTestGridSessionArtifacts.DEVICE_FARM_20150623_LIST_TEST_GRID_SESSION_ARTIFACTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTestGridSessionArtifactsErrorBody
```

**Async**

```python
try:
    await async_client.list_test_grid_session_artifacts(
        XAmzTargetListTestGridSessionArtifacts.DEVICE_FARM_20150623_LIST_TEST_GRID_SESSION_ARTIFACTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTestGridSessionArtifactsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[ListTestGridSessionArtifactsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_test_grid_session_artifacts_error.py)&#93;</code>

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
<summary><code>def list_test_grid_sessions(x_amz_target: XAmzTargetListTestGridSessionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.list_test_grid_sessions(XAmzTargetListTestGridSessions.DEVICE_FARM_20150623_LIST_TEST_GRID_SESSIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTestGridSessionsErrorBody
```

**Async**

```python
try:
    await async_client.list_test_grid_sessions(
        XAmzTargetListTestGridSessions.DEVICE_FARM_20150623_LIST_TEST_GRID_SESSIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTestGridSessionsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[ListTestGridSessionsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_test_grid_sessions_error.py)&#93;</code>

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
<summary><code>def list_tests(x_amz_target: XAmzTargetListTestsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.list_tests(XAmzTargetListTests.DEVICE_FARM_20150623_LIST_TESTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTestsErrorBody
```

**Async**

```python
try:
    await async_client.list_tests(XAmzTargetListTests.DEVICE_FARM_20150623_LIST_TESTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTestsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[ListTestsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_tests_error.py)&#93;</code>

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
<summary><code>def list_unique_problems(x_amz_target: XAmzTargetListUniqueProblemsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.list_unique_problems(XAmzTargetListUniqueProblems.DEVICE_FARM_20150623_LIST_UNIQUE_PROBLEMS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListUniqueProblemsErrorBody
```

**Async**

```python
try:
    await async_client.list_unique_problems(XAmzTargetListUniqueProblems.DEVICE_FARM_20150623_LIST_UNIQUE_PROBLEMS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListUniqueProblemsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[ListUniqueProblemsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_unique_problems_error.py)&#93;</code>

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
<summary><code>def list_uploads(x_amz_target: XAmzTargetListUploadsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.list_uploads(XAmzTargetListUploads.DEVICE_FARM_20150623_LIST_UPLOADS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListUploadsErrorBody
```

**Async**

```python
try:
    await async_client.list_uploads(XAmzTargetListUploads.DEVICE_FARM_20150623_LIST_UPLOADS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListUploadsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[ListUploadsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_uploads_error.py)&#93;</code>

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
<summary><code>def list_vpce_configurations(x_amz_target: XAmzTargetListVpceConfigurationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.list_vpce_configurations(XAmzTargetListVpceConfigurations.DEVICE_FARM_20150623_LIST_VPCE_CONFIGURATIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListVpceConfigurationsErrorBody
```

**Async**

```python
try:
    await async_client.list_vpce_configurations(
        XAmzTargetListVpceConfigurations.DEVICE_FARM_20150623_LIST_VPCE_CONFIGURATIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListVpceConfigurationsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[ListVpceConfigurationsErrorBody](aws_device_farm_aws_device_farm_api/errors/list_vpce_configurations_error.py)&#93;</code>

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
<summary><code>def purchase_offering(x_amz_target: XAmzTargetPurchaseOfferingOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.purchase_offering(XAmzTargetPurchaseOffering.DEVICE_FARM_20150623_PURCHASE_OFFERING)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PurchaseOfferingErrorBody
```

**Async**

```python
try:
    await async_client.purchase_offering(XAmzTargetPurchaseOffering.DEVICE_FARM_20150623_PURCHASE_OFFERING)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PurchaseOfferingErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[PurchaseOfferingErrorBody](aws_device_farm_aws_device_farm_api/errors/purchase_offering_error.py)&#93;</code>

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
<summary><code>def renew_offering(x_amz_target: XAmzTargetRenewOfferingOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.renew_offering(XAmzTargetRenewOffering.DEVICE_FARM_20150623_RENEW_OFFERING)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RenewOfferingErrorBody
```

**Async**

```python
try:
    await async_client.renew_offering(XAmzTargetRenewOffering.DEVICE_FARM_20150623_RENEW_OFFERING)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RenewOfferingErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[RenewOfferingErrorBody](aws_device_farm_aws_device_farm_api/errors/renew_offering_error.py)&#93;</code>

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
<summary><code>def schedule_run(x_amz_target: XAmzTargetScheduleRunOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.schedule_run(XAmzTargetScheduleRun.DEVICE_FARM_20150623_SCHEDULE_RUN)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ScheduleRunErrorBody
```

**Async**

```python
try:
    await async_client.schedule_run(XAmzTargetScheduleRun.DEVICE_FARM_20150623_SCHEDULE_RUN)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ScheduleRunErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[ScheduleRunErrorBody](aws_device_farm_aws_device_farm_api/errors/schedule_run_error.py)&#93;</code>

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
<summary><code>def stop_job(x_amz_target: XAmzTargetStopJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.stop_job(XAmzTargetStopJob.DEVICE_FARM_20150623_STOP_JOB)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopJobErrorBody
```

**Async**

```python
try:
    await async_client.stop_job(XAmzTargetStopJob.DEVICE_FARM_20150623_STOP_JOB)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopJobErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[StopJobErrorBody](aws_device_farm_aws_device_farm_api/errors/stop_job_error.py)&#93;</code>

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
<summary><code>def stop_remote_access_session(x_amz_target: XAmzTargetStopRemoteAccessSessionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.stop_remote_access_session(XAmzTargetStopRemoteAccessSession.DEVICE_FARM_20150623_STOP_REMOTE_ACCESS_SESSION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopRemoteAccessSessionErrorBody
```

**Async**

```python
try:
    await async_client.stop_remote_access_session(
        XAmzTargetStopRemoteAccessSession.DEVICE_FARM_20150623_STOP_REMOTE_ACCESS_SESSION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopRemoteAccessSessionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[StopRemoteAccessSessionErrorBody](aws_device_farm_aws_device_farm_api/errors/stop_remote_access_session_error.py)&#93;</code>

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
<summary><code>def stop_run(x_amz_target: XAmzTargetStopRunOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.stop_run(XAmzTargetStopRun.DEVICE_FARM_20150623_STOP_RUN)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopRunErrorBody
```

**Async**

```python
try:
    await async_client.stop_run(XAmzTargetStopRun.DEVICE_FARM_20150623_STOP_RUN)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopRunErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[StopRunErrorBody](aws_device_farm_aws_device_farm_api/errors/stop_run_error.py)&#93;</code>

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
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.tag_resource(XAmzTargetTagResource.DEVICE_FARM_20150623_TAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    await async_client.tag_resource(XAmzTargetTagResource.DEVICE_FARM_20150623_TAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[TagResourceErrorBody](aws_device_farm_aws_device_farm_api/errors/tag_resource_error.py)&#93;</code>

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
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.untag_resource(XAmzTargetUntagResource.DEVICE_FARM_20150623_UNTAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    await async_client.untag_resource(XAmzTargetUntagResource.DEVICE_FARM_20150623_UNTAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[UntagResourceErrorBody](aws_device_farm_aws_device_farm_api/errors/untag_resource_error.py)&#93;</code>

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
<summary><code>def update_device_instance(x_amz_target: XAmzTargetUpdateDeviceInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.update_device_instance(XAmzTargetUpdateDeviceInstance.DEVICE_FARM_20150623_UPDATE_DEVICE_INSTANCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDeviceInstanceErrorBody
```

**Async**

```python
try:
    await async_client.update_device_instance(
        XAmzTargetUpdateDeviceInstance.DEVICE_FARM_20150623_UPDATE_DEVICE_INSTANCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDeviceInstanceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[UpdateDeviceInstanceErrorBody](aws_device_farm_aws_device_farm_api/errors/update_device_instance_error.py)&#93;</code>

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
<summary><code>def update_device_pool(x_amz_target: XAmzTargetUpdateDevicePoolOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.update_device_pool(XAmzTargetUpdateDevicePool.DEVICE_FARM_20150623_UPDATE_DEVICE_POOL)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDevicePoolErrorBody
```

**Async**

```python
try:
    await async_client.update_device_pool(XAmzTargetUpdateDevicePool.DEVICE_FARM_20150623_UPDATE_DEVICE_POOL)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDevicePoolErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[UpdateDevicePoolErrorBody](aws_device_farm_aws_device_farm_api/errors/update_device_pool_error.py)&#93;</code>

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
<summary><code>def update_instance_profile(x_amz_target: XAmzTargetUpdateInstanceProfileOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.update_instance_profile(XAmzTargetUpdateInstanceProfile.DEVICE_FARM_20150623_UPDATE_INSTANCE_PROFILE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateInstanceProfileErrorBody
```

**Async**

```python
try:
    await async_client.update_instance_profile(
        XAmzTargetUpdateInstanceProfile.DEVICE_FARM_20150623_UPDATE_INSTANCE_PROFILE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateInstanceProfileErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[UpdateInstanceProfileErrorBody](aws_device_farm_aws_device_farm_api/errors/update_instance_profile_error.py)&#93;</code>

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
<summary><code>def update_network_profile(x_amz_target: XAmzTargetUpdateNetworkProfileOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.update_network_profile(XAmzTargetUpdateNetworkProfile.DEVICE_FARM_20150623_UPDATE_NETWORK_PROFILE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateNetworkProfileErrorBody
```

**Async**

```python
try:
    await async_client.update_network_profile(
        XAmzTargetUpdateNetworkProfile.DEVICE_FARM_20150623_UPDATE_NETWORK_PROFILE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateNetworkProfileErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[UpdateNetworkProfileErrorBody](aws_device_farm_aws_device_farm_api/errors/update_network_profile_error.py)&#93;</code>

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
<summary><code>def update_project(x_amz_target: XAmzTargetUpdateProjectOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.update_project(XAmzTargetUpdateProject.DEVICE_FARM_20150623_UPDATE_PROJECT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateProjectErrorBody
```

**Async**

```python
try:
    await async_client.update_project(XAmzTargetUpdateProject.DEVICE_FARM_20150623_UPDATE_PROJECT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateProjectErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[UpdateProjectErrorBody](aws_device_farm_aws_device_farm_api/errors/update_project_error.py)&#93;</code>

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
<summary><code>def update_test_grid_project(x_amz_target: XAmzTargetUpdateTestGridProjectOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.update_test_grid_project(XAmzTargetUpdateTestGridProject.DEVICE_FARM_20150623_UPDATE_TEST_GRID_PROJECT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateTestGridProjectErrorBody
```

**Async**

```python
try:
    await async_client.update_test_grid_project(
        XAmzTargetUpdateTestGridProject.DEVICE_FARM_20150623_UPDATE_TEST_GRID_PROJECT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateTestGridProjectErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[UpdateTestGridProjectErrorBody](aws_device_farm_aws_device_farm_api/errors/update_test_grid_project_error.py)&#93;</code>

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
<summary><code>def update_upload(x_amz_target: XAmzTargetUpdateUploadOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.update_upload(XAmzTargetUpdateUpload.DEVICE_FARM_20150623_UPDATE_UPLOAD)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateUploadErrorBody
```

**Async**

```python
try:
    await async_client.update_upload(XAmzTargetUpdateUpload.DEVICE_FARM_20150623_UPDATE_UPLOAD)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateUploadErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[UpdateUploadErrorBody](aws_device_farm_aws_device_farm_api/errors/update_upload_error.py)&#93;</code>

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
<summary><code>def update_vpce_configuration(x_amz_target: XAmzTargetUpdateVpceConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.update_vpce_configuration(XAmzTargetUpdateVpceConfiguration.DEVICE_FARM_20150623_UPDATE_VPCE_CONFIGURATION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateVpceConfigurationErrorBody
```

**Async**

```python
try:
    await async_client.update_vpce_configuration(
        XAmzTargetUpdateVpceConfiguration.DEVICE_FARM_20150623_UPDATE_VPCE_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateVpceConfigurationErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](aws_device_farm_aws_device_farm_api/core/exceptions.py)&#91;[UpdateVpceConfigurationErrorBody](aws_device_farm_aws_device_farm_api/errors/update_vpce_configuration_error.py)&#93;</code>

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

