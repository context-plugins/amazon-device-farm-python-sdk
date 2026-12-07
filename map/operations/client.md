<!-- Generated file — do not edit; regenerated with the SDK. -->

# Client — operations

Accessor: `client` · Source: `aws_device_farm_aws_device_farm_api/client.py` · 77 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.create_device_pool

- **Route**: `POST /#CreateDevicePool`
- **Auth**: `sigv4`
- **Signature**: `def create_device_pool(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDevicePoolErrorBody]`
- **Error**: `CreateDevicePoolErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target.py` |
| `CreateDevicePoolErrorBody` | `aws_device_farm_aws_device_farm_api/errors/create_device_pool_error.py` |

### client.create_instance_profile

- **Route**: `POST /#CreateInstanceProfile`
- **Auth**: `sigv4`
- **Signature**: `def create_instance_profile(x_amz_target: XAmzTargetCreateInstanceProfileOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateInstanceProfileErrorBody]`
- **Error**: `CreateInstanceProfileErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateInstanceProfileOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_create_instance_profile.py` |
| `CreateInstanceProfileErrorBody` | `aws_device_farm_aws_device_farm_api/errors/create_instance_profile_error.py` |

### client.create_network_profile

- **Route**: `POST /#CreateNetworkProfile`
- **Auth**: `sigv4`
- **Signature**: `def create_network_profile(x_amz_target: XAmzTargetCreateNetworkProfileOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateNetworkProfileErrorBody]`
- **Error**: `CreateNetworkProfileErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateNetworkProfileOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_create_network_profile.py` |
| `CreateNetworkProfileErrorBody` | `aws_device_farm_aws_device_farm_api/errors/create_network_profile_error.py` |

### client.create_project

- **Route**: `POST /#CreateProject`
- **Auth**: `sigv4`
- **Signature**: `def create_project(x_amz_target: XAmzTargetCreateProjectOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateProjectErrorBody]`
- **Error**: `CreateProjectErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateProjectOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_create_project.py` |
| `CreateProjectErrorBody` | `aws_device_farm_aws_device_farm_api/errors/create_project_error.py` |

### client.create_remote_access_session

- **Route**: `POST /#CreateRemoteAccessSession`
- **Auth**: `sigv4`
- **Signature**: `def create_remote_access_session(x_amz_target: XAmzTargetCreateRemoteAccessSessionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateRemoteAccessSessionErrorBody]`
- **Error**: `CreateRemoteAccessSessionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateRemoteAccessSessionOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_create_remote_access_session.py` |
| `CreateRemoteAccessSessionErrorBody` | `aws_device_farm_aws_device_farm_api/errors/create_remote_access_session_error.py` |

### client.create_test_grid_project

- **Route**: `POST /#CreateTestGridProject`
- **Auth**: `sigv4`
- **Signature**: `def create_test_grid_project(x_amz_target: XAmzTargetCreateTestGridProjectOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateTestGridProjectErrorBody]`
- **Error**: `CreateTestGridProjectErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateTestGridProjectOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_create_test_grid_project.py` |
| `CreateTestGridProjectErrorBody` | `aws_device_farm_aws_device_farm_api/errors/create_test_grid_project_error.py` |

### client.create_test_grid_url

- **Route**: `POST /#CreateTestGridUrl`
- **Auth**: `sigv4`
- **Signature**: `def create_test_grid_url(x_amz_target: XAmzTargetCreateTestGridUrlOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateTestGridUrlErrorBody]`
- **Error**: `CreateTestGridUrlErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateTestGridUrlOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_create_test_grid_url.py` |
| `CreateTestGridUrlErrorBody` | `aws_device_farm_aws_device_farm_api/errors/create_test_grid_url_error.py` |

### client.create_upload

- **Route**: `POST /#CreateUpload`
- **Auth**: `sigv4`
- **Signature**: `def create_upload(x_amz_target: XAmzTargetCreateUploadOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateUploadErrorBody]`
- **Error**: `CreateUploadErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateUploadOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_create_upload.py` |
| `CreateUploadErrorBody` | `aws_device_farm_aws_device_farm_api/errors/create_upload_error.py` |

### client.create_vpce_configuration

- **Route**: `POST /#CreateVPCEConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def create_vpce_configuration(x_amz_target: XAmzTargetCreateVpceConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateVpceConfigurationErrorBody]`
- **Error**: `CreateVpceConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateVpceConfigurationOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_create_vpce_configuration.py` |
| `CreateVpceConfigurationErrorBody` | `aws_device_farm_aws_device_farm_api/errors/create_vpce_configuration_error.py` |

### client.delete_device_pool

- **Route**: `POST /#DeleteDevicePool`
- **Auth**: `sigv4`
- **Signature**: `def delete_device_pool(x_amz_target: XAmzTargetDeleteDevicePoolOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDevicePoolErrorBody]`
- **Error**: `DeleteDevicePoolErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteDevicePoolOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_delete_device_pool.py` |
| `DeleteDevicePoolErrorBody` | `aws_device_farm_aws_device_farm_api/errors/delete_device_pool_error.py` |

### client.delete_instance_profile

- **Route**: `POST /#DeleteInstanceProfile`
- **Auth**: `sigv4`
- **Signature**: `def delete_instance_profile(x_amz_target: XAmzTargetDeleteInstanceProfileOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteInstanceProfileErrorBody]`
- **Error**: `DeleteInstanceProfileErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteInstanceProfileOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_delete_instance_profile.py` |
| `DeleteInstanceProfileErrorBody` | `aws_device_farm_aws_device_farm_api/errors/delete_instance_profile_error.py` |

### client.delete_network_profile

- **Route**: `POST /#DeleteNetworkProfile`
- **Auth**: `sigv4`
- **Signature**: `def delete_network_profile(x_amz_target: XAmzTargetDeleteNetworkProfileOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteNetworkProfileErrorBody]`
- **Error**: `DeleteNetworkProfileErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteNetworkProfileOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_delete_network_profile.py` |
| `DeleteNetworkProfileErrorBody` | `aws_device_farm_aws_device_farm_api/errors/delete_network_profile_error.py` |

### client.delete_project

- **Route**: `POST /#DeleteProject`
- **Auth**: `sigv4`
- **Signature**: `def delete_project(x_amz_target: XAmzTargetDeleteProjectOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteProjectErrorBody]`
- **Error**: `DeleteProjectErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteProjectOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_delete_project.py` |
| `DeleteProjectErrorBody` | `aws_device_farm_aws_device_farm_api/errors/delete_project_error.py` |

### client.delete_remote_access_session

- **Route**: `POST /#DeleteRemoteAccessSession`
- **Auth**: `sigv4`
- **Signature**: `def delete_remote_access_session(x_amz_target: XAmzTargetDeleteRemoteAccessSessionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteRemoteAccessSessionErrorBody]`
- **Error**: `DeleteRemoteAccessSessionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteRemoteAccessSessionOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_delete_remote_access_session.py` |
| `DeleteRemoteAccessSessionErrorBody` | `aws_device_farm_aws_device_farm_api/errors/delete_remote_access_session_error.py` |

### client.delete_run

- **Route**: `POST /#DeleteRun`
- **Auth**: `sigv4`
- **Signature**: `def delete_run(x_amz_target: XAmzTargetDeleteRunOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteRunErrorBody]`
- **Error**: `DeleteRunErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteRunOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_delete_run.py` |
| `DeleteRunErrorBody` | `aws_device_farm_aws_device_farm_api/errors/delete_run_error.py` |

### client.delete_test_grid_project

- **Route**: `POST /#DeleteTestGridProject`
- **Auth**: `sigv4`
- **Signature**: `def delete_test_grid_project(x_amz_target: XAmzTargetDeleteTestGridProjectOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteTestGridProjectErrorBody]`
- **Error**: `DeleteTestGridProjectErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteTestGridProjectOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_delete_test_grid_project.py` |
| `DeleteTestGridProjectErrorBody` | `aws_device_farm_aws_device_farm_api/errors/delete_test_grid_project_error.py` |

### client.delete_upload

- **Route**: `POST /#DeleteUpload`
- **Auth**: `sigv4`
- **Signature**: `def delete_upload(x_amz_target: XAmzTargetDeleteUploadOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteUploadErrorBody]`
- **Error**: `DeleteUploadErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteUploadOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_delete_upload.py` |
| `DeleteUploadErrorBody` | `aws_device_farm_aws_device_farm_api/errors/delete_upload_error.py` |

### client.delete_vpce_configuration

- **Route**: `POST /#DeleteVPCEConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def delete_vpce_configuration(x_amz_target: XAmzTargetDeleteVpceConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteVpceConfigurationErrorBody]`
- **Error**: `DeleteVpceConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteVpceConfigurationOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_delete_vpce_configuration.py` |
| `DeleteVpceConfigurationErrorBody` | `aws_device_farm_aws_device_farm_api/errors/delete_vpce_configuration_error.py` |

### client.get_account_settings

- **Route**: `POST /#GetAccountSettings`
- **Auth**: `sigv4`
- **Signature**: `def get_account_settings(x_amz_target: XAmzTargetGetAccountSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetAccountSettingsErrorBody]`
- **Error**: `GetAccountSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetAccountSettingsOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_get_account_settings.py` |
| `GetAccountSettingsErrorBody` | `aws_device_farm_aws_device_farm_api/errors/get_account_settings_error.py` |

### client.get_device

- **Route**: `POST /#GetDevice`
- **Auth**: `sigv4`
- **Signature**: `def get_device(x_amz_target: XAmzTargetGetDeviceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDeviceErrorBody]`
- **Error**: `GetDeviceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDeviceOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_get_device.py` |
| `GetDeviceErrorBody` | `aws_device_farm_aws_device_farm_api/errors/get_device_error.py` |

### client.get_device_instance

- **Route**: `POST /#GetDeviceInstance`
- **Auth**: `sigv4`
- **Signature**: `def get_device_instance(x_amz_target: XAmzTargetGetDeviceInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDeviceInstanceErrorBody]`
- **Error**: `GetDeviceInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDeviceInstanceOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_get_device_instance.py` |
| `GetDeviceInstanceErrorBody` | `aws_device_farm_aws_device_farm_api/errors/get_device_instance_error.py` |

### client.get_device_pool

- **Route**: `POST /#GetDevicePool`
- **Auth**: `sigv4`
- **Signature**: `def get_device_pool(x_amz_target: XAmzTargetGetDevicePoolOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDevicePoolErrorBody]`
- **Error**: `GetDevicePoolErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDevicePoolOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_get_device_pool.py` |
| `GetDevicePoolErrorBody` | `aws_device_farm_aws_device_farm_api/errors/get_device_pool_error.py` |

### client.get_device_pool_compatibility

- **Route**: `POST /#GetDevicePoolCompatibility`
- **Auth**: `sigv4`
- **Signature**: `def get_device_pool_compatibility(x_amz_target: XAmzTargetGetDevicePoolCompatibilityOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDevicePoolCompatibilityErrorBody]`
- **Error**: `GetDevicePoolCompatibilityErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDevicePoolCompatibilityOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_get_device_pool_compatibility.py` |
| `GetDevicePoolCompatibilityErrorBody` | `aws_device_farm_aws_device_farm_api/errors/get_device_pool_compatibility_error.py` |

### client.get_instance_profile

- **Route**: `POST /#GetInstanceProfile`
- **Auth**: `sigv4`
- **Signature**: `def get_instance_profile(x_amz_target: XAmzTargetGetInstanceProfileOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetInstanceProfileErrorBody]`
- **Error**: `GetInstanceProfileErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetInstanceProfileOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_get_instance_profile.py` |
| `GetInstanceProfileErrorBody` | `aws_device_farm_aws_device_farm_api/errors/get_instance_profile_error.py` |

### client.get_job

- **Route**: `POST /#GetJob`
- **Auth**: `sigv4`
- **Signature**: `def get_job(x_amz_target: XAmzTargetGetJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetJobErrorBody]`
- **Error**: `GetJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetJobOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_get_job.py` |
| `GetJobErrorBody` | `aws_device_farm_aws_device_farm_api/errors/get_job_error.py` |

### client.get_network_profile

- **Route**: `POST /#GetNetworkProfile`
- **Auth**: `sigv4`
- **Signature**: `def get_network_profile(x_amz_target: XAmzTargetGetNetworkProfileOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetNetworkProfileErrorBody]`
- **Error**: `GetNetworkProfileErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetNetworkProfileOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_get_network_profile.py` |
| `GetNetworkProfileErrorBody` | `aws_device_farm_aws_device_farm_api/errors/get_network_profile_error.py` |

### client.get_offering_status

- **Route**: `POST /#GetOfferingStatus`
- **Auth**: `sigv4`
- **Signature**: `def get_offering_status(x_amz_target: XAmzTargetGetOfferingStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetOfferingStatusErrorBody]`
- **Error**: `GetOfferingStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetOfferingStatusOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_get_offering_status.py` |
| `GetOfferingStatusErrorBody` | `aws_device_farm_aws_device_farm_api/errors/get_offering_status_error.py` |

### client.get_project

- **Route**: `POST /#GetProject`
- **Auth**: `sigv4`
- **Signature**: `def get_project(x_amz_target: XAmzTargetGetProjectOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetProjectErrorBody]`
- **Error**: `GetProjectErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetProjectOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_get_project.py` |
| `GetProjectErrorBody` | `aws_device_farm_aws_device_farm_api/errors/get_project_error.py` |

### client.get_remote_access_session

- **Route**: `POST /#GetRemoteAccessSession`
- **Auth**: `sigv4`
- **Signature**: `def get_remote_access_session(x_amz_target: XAmzTargetGetRemoteAccessSessionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRemoteAccessSessionErrorBody]`
- **Error**: `GetRemoteAccessSessionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetRemoteAccessSessionOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_get_remote_access_session.py` |
| `GetRemoteAccessSessionErrorBody` | `aws_device_farm_aws_device_farm_api/errors/get_remote_access_session_error.py` |

### client.get_run

- **Route**: `POST /#GetRun`
- **Auth**: `sigv4`
- **Signature**: `def get_run(x_amz_target: XAmzTargetGetRunOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRunErrorBody]`
- **Error**: `GetRunErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetRunOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_get_run.py` |
| `GetRunErrorBody` | `aws_device_farm_aws_device_farm_api/errors/get_run_error.py` |

### client.get_suite

- **Route**: `POST /#GetSuite`
- **Auth**: `sigv4`
- **Signature**: `def get_suite(x_amz_target: XAmzTargetGetSuiteOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetSuiteErrorBody]`
- **Error**: `GetSuiteErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetSuiteOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_get_suite.py` |
| `GetSuiteErrorBody` | `aws_device_farm_aws_device_farm_api/errors/get_suite_error.py` |

### client.get_test

- **Route**: `POST /#GetTest`
- **Auth**: `sigv4`
- **Signature**: `def get_test(x_amz_target: XAmzTargetGetTestOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetTestErrorBody]`
- **Error**: `GetTestErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetTestOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_get_test.py` |
| `GetTestErrorBody` | `aws_device_farm_aws_device_farm_api/errors/get_test_error.py` |

### client.get_test_grid_project

- **Route**: `POST /#GetTestGridProject`
- **Auth**: `sigv4`
- **Signature**: `def get_test_grid_project(x_amz_target: XAmzTargetGetTestGridProjectOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetTestGridProjectErrorBody]`
- **Error**: `GetTestGridProjectErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetTestGridProjectOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_get_test_grid_project.py` |
| `GetTestGridProjectErrorBody` | `aws_device_farm_aws_device_farm_api/errors/get_test_grid_project_error.py` |

### client.get_test_grid_session

- **Route**: `POST /#GetTestGridSession`
- **Auth**: `sigv4`
- **Signature**: `def get_test_grid_session(x_amz_target: XAmzTargetGetTestGridSessionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetTestGridSessionErrorBody]`
- **Error**: `GetTestGridSessionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetTestGridSessionOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_get_test_grid_session.py` |
| `GetTestGridSessionErrorBody` | `aws_device_farm_aws_device_farm_api/errors/get_test_grid_session_error.py` |

### client.get_upload

- **Route**: `POST /#GetUpload`
- **Auth**: `sigv4`
- **Signature**: `def get_upload(x_amz_target: XAmzTargetGetUploadOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetUploadErrorBody]`
- **Error**: `GetUploadErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetUploadOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_get_upload.py` |
| `GetUploadErrorBody` | `aws_device_farm_aws_device_farm_api/errors/get_upload_error.py` |

### client.get_vpce_configuration

- **Route**: `POST /#GetVPCEConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def get_vpce_configuration(x_amz_target: XAmzTargetGetVpceConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetVpceConfigurationErrorBody]`
- **Error**: `GetVpceConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetVpceConfigurationOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_get_vpce_configuration.py` |
| `GetVpceConfigurationErrorBody` | `aws_device_farm_aws_device_farm_api/errors/get_vpce_configuration_error.py` |

### client.install_to_remote_access_session

- **Route**: `POST /#InstallToRemoteAccessSession`
- **Auth**: `sigv4`
- **Signature**: `def install_to_remote_access_session(x_amz_target: XAmzTargetInstallToRemoteAccessSessionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, InstallToRemoteAccessSessionErrorBody]`
- **Error**: `InstallToRemoteAccessSessionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetInstallToRemoteAccessSessionOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_install_to_remote_access_session.py` |
| `InstallToRemoteAccessSessionErrorBody` | `aws_device_farm_aws_device_farm_api/errors/install_to_remote_access_session_error.py` |

### client.list_artifacts

- **Route**: `POST /#ListArtifacts`
- **Auth**: `sigv4`
- **Signature**: `def list_artifacts(x_amz_target: XAmzTargetListArtifactsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListArtifactsErrorBody]`
- **Error**: `ListArtifactsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListArtifactsOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_artifacts.py` |
| `ListArtifactsErrorBody` | `aws_device_farm_aws_device_farm_api/errors/list_artifacts_error.py` |

### client.list_device_instances

- **Route**: `POST /#ListDeviceInstances`
- **Auth**: `sigv4`
- **Signature**: `def list_device_instances(x_amz_target: XAmzTargetListDeviceInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListDeviceInstancesErrorBody]`
- **Error**: `ListDeviceInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListDeviceInstancesOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_device_instances.py` |
| `ListDeviceInstancesErrorBody` | `aws_device_farm_aws_device_farm_api/errors/list_device_instances_error.py` |

### client.list_device_pools

- **Route**: `POST /#ListDevicePools`
- **Auth**: `sigv4`
- **Signature**: `def list_device_pools(x_amz_target: XAmzTargetListDevicePoolsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListDevicePoolsErrorBody]`
- **Error**: `ListDevicePoolsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListDevicePoolsOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_device_pools.py` |
| `ListDevicePoolsErrorBody` | `aws_device_farm_aws_device_farm_api/errors/list_device_pools_error.py` |

### client.list_devices

- **Route**: `POST /#ListDevices`
- **Auth**: `sigv4`
- **Signature**: `def list_devices(x_amz_target: XAmzTargetListDevicesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListDevicesErrorBody]`
- **Error**: `ListDevicesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListDevicesOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_devices.py` |
| `ListDevicesErrorBody` | `aws_device_farm_aws_device_farm_api/errors/list_devices_error.py` |

### client.list_instance_profiles

- **Route**: `POST /#ListInstanceProfiles`
- **Auth**: `sigv4`
- **Signature**: `def list_instance_profiles(x_amz_target: XAmzTargetListInstanceProfilesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListInstanceProfilesErrorBody]`
- **Error**: `ListInstanceProfilesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListInstanceProfilesOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_instance_profiles.py` |
| `ListInstanceProfilesErrorBody` | `aws_device_farm_aws_device_farm_api/errors/list_instance_profiles_error.py` |

### client.list_jobs

- **Route**: `POST /#ListJobs`
- **Auth**: `sigv4`
- **Signature**: `def list_jobs(x_amz_target: XAmzTargetListJobsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListJobsErrorBody]`
- **Error**: `ListJobsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListJobsOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_jobs.py` |
| `ListJobsErrorBody` | `aws_device_farm_aws_device_farm_api/errors/list_jobs_error.py` |

### client.list_network_profiles

- **Route**: `POST /#ListNetworkProfiles`
- **Auth**: `sigv4`
- **Signature**: `def list_network_profiles(x_amz_target: XAmzTargetListNetworkProfilesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListNetworkProfilesErrorBody]`
- **Error**: `ListNetworkProfilesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListNetworkProfilesOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_network_profiles.py` |
| `ListNetworkProfilesErrorBody` | `aws_device_farm_aws_device_farm_api/errors/list_network_profiles_error.py` |

### client.list_offering_promotions

- **Route**: `POST /#ListOfferingPromotions`
- **Auth**: `sigv4`
- **Signature**: `def list_offering_promotions(x_amz_target: XAmzTargetListOfferingPromotionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListOfferingPromotionsErrorBody]`
- **Error**: `ListOfferingPromotionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListOfferingPromotionsOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_offering_promotions.py` |
| `ListOfferingPromotionsErrorBody` | `aws_device_farm_aws_device_farm_api/errors/list_offering_promotions_error.py` |

### client.list_offering_transactions

- **Route**: `POST /#ListOfferingTransactions`
- **Auth**: `sigv4`
- **Signature**: `def list_offering_transactions(x_amz_target: XAmzTargetListOfferingTransactionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListOfferingTransactionsErrorBody]`
- **Error**: `ListOfferingTransactionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListOfferingTransactionsOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_offering_transactions.py` |
| `ListOfferingTransactionsErrorBody` | `aws_device_farm_aws_device_farm_api/errors/list_offering_transactions_error.py` |

### client.list_offerings

- **Route**: `POST /#ListOfferings`
- **Auth**: `sigv4`
- **Signature**: `def list_offerings(x_amz_target: XAmzTargetListOfferingsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListOfferingsErrorBody]`
- **Error**: `ListOfferingsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListOfferingsOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_offerings.py` |
| `ListOfferingsErrorBody` | `aws_device_farm_aws_device_farm_api/errors/list_offerings_error.py` |

### client.list_projects

- **Route**: `POST /#ListProjects`
- **Auth**: `sigv4`
- **Signature**: `def list_projects(x_amz_target: XAmzTargetListProjectsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListProjectsErrorBody]`
- **Error**: `ListProjectsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListProjectsOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_projects.py` |
| `ListProjectsErrorBody` | `aws_device_farm_aws_device_farm_api/errors/list_projects_error.py` |

### client.list_remote_access_sessions

- **Route**: `POST /#ListRemoteAccessSessions`
- **Auth**: `sigv4`
- **Signature**: `def list_remote_access_sessions(x_amz_target: XAmzTargetListRemoteAccessSessionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListRemoteAccessSessionsErrorBody]`
- **Error**: `ListRemoteAccessSessionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListRemoteAccessSessionsOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_remote_access_sessions.py` |
| `ListRemoteAccessSessionsErrorBody` | `aws_device_farm_aws_device_farm_api/errors/list_remote_access_sessions_error.py` |

### client.list_runs

- **Route**: `POST /#ListRuns`
- **Auth**: `sigv4`
- **Signature**: `def list_runs(x_amz_target: XAmzTargetListRunsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListRunsErrorBody]`
- **Error**: `ListRunsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListRunsOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_runs.py` |
| `ListRunsErrorBody` | `aws_device_farm_aws_device_farm_api/errors/list_runs_error.py` |

### client.list_samples

- **Route**: `POST /#ListSamples`
- **Auth**: `sigv4`
- **Signature**: `def list_samples(x_amz_target: XAmzTargetListSamplesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListSamplesErrorBody]`
- **Error**: `ListSamplesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListSamplesOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_samples.py` |
| `ListSamplesErrorBody` | `aws_device_farm_aws_device_farm_api/errors/list_samples_error.py` |

### client.list_suites

- **Route**: `POST /#ListSuites`
- **Auth**: `sigv4`
- **Signature**: `def list_suites(x_amz_target: XAmzTargetListSuitesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListSuitesErrorBody]`
- **Error**: `ListSuitesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListSuitesOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_suites.py` |
| `ListSuitesErrorBody` | `aws_device_farm_aws_device_farm_api/errors/list_suites_error.py` |

### client.list_tags_for_resource

- **Route**: `POST /#ListTagsForResource`
- **Auth**: `sigv4`
- **Signature**: `def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTagsForResourceOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_tags_for_resource.py` |
| `ListTagsForResourceErrorBody` | `aws_device_farm_aws_device_farm_api/errors/list_tags_for_resource_error.py` |

### client.list_test_grid_projects

- **Route**: `POST /#ListTestGridProjects`
- **Auth**: `sigv4`
- **Signature**: `def list_test_grid_projects(x_amz_target: XAmzTargetListTestGridProjectsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTestGridProjectsErrorBody]`
- **Error**: `ListTestGridProjectsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTestGridProjectsOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_test_grid_projects.py` |
| `ListTestGridProjectsErrorBody` | `aws_device_farm_aws_device_farm_api/errors/list_test_grid_projects_error.py` |

### client.list_test_grid_session_actions

- **Route**: `POST /#ListTestGridSessionActions`
- **Auth**: `sigv4`
- **Signature**: `def list_test_grid_session_actions(x_amz_target: XAmzTargetListTestGridSessionActionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTestGridSessionActionsErrorBody]`
- **Error**: `ListTestGridSessionActionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTestGridSessionActionsOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_test_grid_session_actions.py` |
| `ListTestGridSessionActionsErrorBody` | `aws_device_farm_aws_device_farm_api/errors/list_test_grid_session_actions_error.py` |

### client.list_test_grid_session_artifacts

- **Route**: `POST /#ListTestGridSessionArtifacts`
- **Auth**: `sigv4`
- **Signature**: `def list_test_grid_session_artifacts(x_amz_target: XAmzTargetListTestGridSessionArtifactsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTestGridSessionArtifactsErrorBody]`
- **Error**: `ListTestGridSessionArtifactsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTestGridSessionArtifactsOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_test_grid_session_artifacts.py` |
| `ListTestGridSessionArtifactsErrorBody` | `aws_device_farm_aws_device_farm_api/errors/list_test_grid_session_artifacts_error.py` |

### client.list_test_grid_sessions

- **Route**: `POST /#ListTestGridSessions`
- **Auth**: `sigv4`
- **Signature**: `def list_test_grid_sessions(x_amz_target: XAmzTargetListTestGridSessionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTestGridSessionsErrorBody]`
- **Error**: `ListTestGridSessionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTestGridSessionsOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_test_grid_sessions.py` |
| `ListTestGridSessionsErrorBody` | `aws_device_farm_aws_device_farm_api/errors/list_test_grid_sessions_error.py` |

### client.list_tests

- **Route**: `POST /#ListTests`
- **Auth**: `sigv4`
- **Signature**: `def list_tests(x_amz_target: XAmzTargetListTestsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTestsErrorBody]`
- **Error**: `ListTestsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTestsOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_tests.py` |
| `ListTestsErrorBody` | `aws_device_farm_aws_device_farm_api/errors/list_tests_error.py` |

### client.list_unique_problems

- **Route**: `POST /#ListUniqueProblems`
- **Auth**: `sigv4`
- **Signature**: `def list_unique_problems(x_amz_target: XAmzTargetListUniqueProblemsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListUniqueProblemsErrorBody]`
- **Error**: `ListUniqueProblemsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListUniqueProblemsOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_unique_problems.py` |
| `ListUniqueProblemsErrorBody` | `aws_device_farm_aws_device_farm_api/errors/list_unique_problems_error.py` |

### client.list_uploads

- **Route**: `POST /#ListUploads`
- **Auth**: `sigv4`
- **Signature**: `def list_uploads(x_amz_target: XAmzTargetListUploadsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListUploadsErrorBody]`
- **Error**: `ListUploadsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListUploadsOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_uploads.py` |
| `ListUploadsErrorBody` | `aws_device_farm_aws_device_farm_api/errors/list_uploads_error.py` |

### client.list_vpce_configurations

- **Route**: `POST /#ListVPCEConfigurations`
- **Auth**: `sigv4`
- **Signature**: `def list_vpce_configurations(x_amz_target: XAmzTargetListVpceConfigurationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListVpceConfigurationsErrorBody]`
- **Error**: `ListVpceConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListVpceConfigurationsOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_list_vpce_configurations.py` |
| `ListVpceConfigurationsErrorBody` | `aws_device_farm_aws_device_farm_api/errors/list_vpce_configurations_error.py` |

### client.purchase_offering

- **Route**: `POST /#PurchaseOffering`
- **Auth**: `sigv4`
- **Signature**: `def purchase_offering(x_amz_target: XAmzTargetPurchaseOfferingOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PurchaseOfferingErrorBody]`
- **Error**: `PurchaseOfferingErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPurchaseOfferingOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_purchase_offering.py` |
| `PurchaseOfferingErrorBody` | `aws_device_farm_aws_device_farm_api/errors/purchase_offering_error.py` |

### client.renew_offering

- **Route**: `POST /#RenewOffering`
- **Auth**: `sigv4`
- **Signature**: `def renew_offering(x_amz_target: XAmzTargetRenewOfferingOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RenewOfferingErrorBody]`
- **Error**: `RenewOfferingErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRenewOfferingOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_renew_offering.py` |
| `RenewOfferingErrorBody` | `aws_device_farm_aws_device_farm_api/errors/renew_offering_error.py` |

### client.schedule_run

- **Route**: `POST /#ScheduleRun`
- **Auth**: `sigv4`
- **Signature**: `def schedule_run(x_amz_target: XAmzTargetScheduleRunOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ScheduleRunErrorBody]`
- **Error**: `ScheduleRunErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetScheduleRunOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_schedule_run.py` |
| `ScheduleRunErrorBody` | `aws_device_farm_aws_device_farm_api/errors/schedule_run_error.py` |

### client.stop_job

- **Route**: `POST /#StopJob`
- **Auth**: `sigv4`
- **Signature**: `def stop_job(x_amz_target: XAmzTargetStopJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopJobErrorBody]`
- **Error**: `StopJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopJobOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_stop_job.py` |
| `StopJobErrorBody` | `aws_device_farm_aws_device_farm_api/errors/stop_job_error.py` |

### client.stop_remote_access_session

- **Route**: `POST /#StopRemoteAccessSession`
- **Auth**: `sigv4`
- **Signature**: `def stop_remote_access_session(x_amz_target: XAmzTargetStopRemoteAccessSessionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopRemoteAccessSessionErrorBody]`
- **Error**: `StopRemoteAccessSessionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopRemoteAccessSessionOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_stop_remote_access_session.py` |
| `StopRemoteAccessSessionErrorBody` | `aws_device_farm_aws_device_farm_api/errors/stop_remote_access_session_error.py` |

### client.stop_run

- **Route**: `POST /#StopRun`
- **Auth**: `sigv4`
- **Signature**: `def stop_run(x_amz_target: XAmzTargetStopRunOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopRunErrorBody]`
- **Error**: `StopRunErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopRunOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_stop_run.py` |
| `StopRunErrorBody` | `aws_device_farm_aws_device_farm_api/errors/stop_run_error.py` |

### client.tag_resource

- **Route**: `POST /#TagResource`
- **Auth**: `sigv4`
- **Signature**: `def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagResourceOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_tag_resource.py` |
| `TagResourceErrorBody` | `aws_device_farm_aws_device_farm_api/errors/tag_resource_error.py` |

### client.untag_resource

- **Route**: `POST /#UntagResource`
- **Auth**: `sigv4`
- **Signature**: `def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagResourceOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_untag_resource.py` |
| `UntagResourceErrorBody` | `aws_device_farm_aws_device_farm_api/errors/untag_resource_error.py` |

### client.update_device_instance

- **Route**: `POST /#UpdateDeviceInstance`
- **Auth**: `sigv4`
- **Signature**: `def update_device_instance(x_amz_target: XAmzTargetUpdateDeviceInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateDeviceInstanceErrorBody]`
- **Error**: `UpdateDeviceInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateDeviceInstanceOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_update_device_instance.py` |
| `UpdateDeviceInstanceErrorBody` | `aws_device_farm_aws_device_farm_api/errors/update_device_instance_error.py` |

### client.update_device_pool

- **Route**: `POST /#UpdateDevicePool`
- **Auth**: `sigv4`
- **Signature**: `def update_device_pool(x_amz_target: XAmzTargetUpdateDevicePoolOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateDevicePoolErrorBody]`
- **Error**: `UpdateDevicePoolErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateDevicePoolOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_update_device_pool.py` |
| `UpdateDevicePoolErrorBody` | `aws_device_farm_aws_device_farm_api/errors/update_device_pool_error.py` |

### client.update_instance_profile

- **Route**: `POST /#UpdateInstanceProfile`
- **Auth**: `sigv4`
- **Signature**: `def update_instance_profile(x_amz_target: XAmzTargetUpdateInstanceProfileOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateInstanceProfileErrorBody]`
- **Error**: `UpdateInstanceProfileErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateInstanceProfileOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_update_instance_profile.py` |
| `UpdateInstanceProfileErrorBody` | `aws_device_farm_aws_device_farm_api/errors/update_instance_profile_error.py` |

### client.update_network_profile

- **Route**: `POST /#UpdateNetworkProfile`
- **Auth**: `sigv4`
- **Signature**: `def update_network_profile(x_amz_target: XAmzTargetUpdateNetworkProfileOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateNetworkProfileErrorBody]`
- **Error**: `UpdateNetworkProfileErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateNetworkProfileOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_update_network_profile.py` |
| `UpdateNetworkProfileErrorBody` | `aws_device_farm_aws_device_farm_api/errors/update_network_profile_error.py` |

### client.update_project

- **Route**: `POST /#UpdateProject`
- **Auth**: `sigv4`
- **Signature**: `def update_project(x_amz_target: XAmzTargetUpdateProjectOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateProjectErrorBody]`
- **Error**: `UpdateProjectErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateProjectOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_update_project.py` |
| `UpdateProjectErrorBody` | `aws_device_farm_aws_device_farm_api/errors/update_project_error.py` |

### client.update_test_grid_project

- **Route**: `POST /#UpdateTestGridProject`
- **Auth**: `sigv4`
- **Signature**: `def update_test_grid_project(x_amz_target: XAmzTargetUpdateTestGridProjectOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateTestGridProjectErrorBody]`
- **Error**: `UpdateTestGridProjectErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateTestGridProjectOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_update_test_grid_project.py` |
| `UpdateTestGridProjectErrorBody` | `aws_device_farm_aws_device_farm_api/errors/update_test_grid_project_error.py` |

### client.update_upload

- **Route**: `POST /#UpdateUpload`
- **Auth**: `sigv4`
- **Signature**: `def update_upload(x_amz_target: XAmzTargetUpdateUploadOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateUploadErrorBody]`
- **Error**: `UpdateUploadErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateUploadOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_update_upload.py` |
| `UpdateUploadErrorBody` | `aws_device_farm_aws_device_farm_api/errors/update_upload_error.py` |

### client.update_vpce_configuration

- **Route**: `POST /#UpdateVPCEConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def update_vpce_configuration(x_amz_target: XAmzTargetUpdateVpceConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateVpceConfigurationErrorBody]`
- **Error**: `UpdateVpceConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateVpceConfigurationOrStr` | `aws_device_farm_aws_device_farm_api/models/enums/x_amz_target_update_vpce_configuration.py` |
| `UpdateVpceConfigurationErrorBody` | `aws_device_farm_aws_device_farm_api/errors/update_vpce_configuration_error.py` |

