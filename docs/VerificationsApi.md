# addressproofs.VerificationsApi

All URIs are relative to *https://addressproofs.com/api/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**cancel_verification**](VerificationsApi.md#cancel_verification) | **POST** /verifications/{id}/cancel | Cancel a pending verification
[**check_verification_coverage**](VerificationsApi.md#check_verification_coverage) | **GET** /verifications/{id}/covers | Check whether a verified proof covers an address
[**create_verification**](VerificationsApi.md#create_verification) | **POST** /verifications | Create a verification
[**get_verification**](VerificationsApi.md#get_verification) | **GET** /verifications/{id} | Get a verification
[**get_verification_evidence**](VerificationsApi.md#get_verification_evidence) | **GET** /verifications/{id}/evidence | Get the signed evidence bundle
[**get_verification_screenshot**](VerificationsApi.md#get_verification_screenshot) | **GET** /verifications/{id}/screenshot | Download the customer&#39;s screenshot
[**list_verifications**](VerificationsApi.md#list_verifications) | **GET** /verifications | List verifications
[**review_verification**](VerificationsApi.md#review_verification) | **POST** /verifications/{id}/review | Approve or reject a verification that needs review


# **cancel_verification**
> Verification cancel_verification(id)

Cancel a pending verification

The link stops working. Only pending verifications can be canceled.

### Example

* Bearer Authentication (bearerAuth):

```python
import addressproofs
from addressproofs.models.verification import Verification
from addressproofs.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://addressproofs.com/api/v1
# See configuration.py for a list of all supported configuration parameters.
configuration = addressproofs.Configuration(
    host = "https://addressproofs.com/api/v1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: bearerAuth
configuration = addressproofs.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with addressproofs.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = addressproofs.VerificationsApi(api_client)
    id = 'ver_3kQ9mT2xLp8VwR4nYc6b' # str | The verification id (ver_…).

    try:
        # Cancel a pending verification
        api_response = api_instance.cancel_verification(id)
        print("The response of VerificationsApi->cancel_verification:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VerificationsApi->cancel_verification: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The verification id (ver_…). | 

### Return type

[**Verification**](Verification.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**401** | Missing, malformed or revoked API key. |  -  |
**403** | The organization is suspended (account_suspended), or the API key&#39;s access level is too low for this call (insufficient_scope): read keys can only GET, and customer erase, close, reopen and restore need an admin key. |  -  |
**404** | No such verification for this organization. |  -  |
**409** | The verification isn&#39;t pending (conflict). |  -  |
**429** | Too many requests (rate_limited). Retry after a minute. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **check_verification_coverage**
> Coverage check_verification_coverage(id, address, max_index=max_index)

Check whether a verified proof covers an address

A whole-wallet (xpub) proof covers every receive and change address of the account up to `max_index`. Any other proof covers only its own address.

### Example

* Bearer Authentication (bearerAuth):

```python
import addressproofs
from addressproofs.models.coverage import Coverage
from addressproofs.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://addressproofs.com/api/v1
# See configuration.py for a list of all supported configuration parameters.
configuration = addressproofs.Configuration(
    host = "https://addressproofs.com/api/v1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: bearerAuth
configuration = addressproofs.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with addressproofs.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = addressproofs.VerificationsApi(api_client)
    id = 'ver_3kQ9mT2xLp8VwR4nYc6b' # str | The verification id (ver_…).
    address = 'address_example' # str | 
    max_index = 1000 # int |  (optional) (default to 1000)

    try:
        # Check whether a verified proof covers an address
        api_response = api_instance.check_verification_coverage(id, address, max_index=max_index)
        print("The response of VerificationsApi->check_verification_coverage:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VerificationsApi->check_verification_coverage: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The verification id (ver_…). | 
 **address** | **str**|  | 
 **max_index** | **int**|  | [optional] [default to 1000]

### Return type

[**Coverage**](Coverage.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Invalid request: a parameter is missing or wrong (see error.param). |  -  |
**401** | Missing, malformed or revoked API key. |  -  |
**403** | The organization is suspended (account_suspended), or the API key&#39;s access level is too low for this call (insufficient_scope): read keys can only GET, and customer erase, close, reopen and restore need an admin key. |  -  |
**404** | No such verification for this organization. |  -  |
**429** | Too many requests (rate_limited). Retry after a minute. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_verification**
> Verification create_verification(create_verification_request)

Create a verification

Creates a single-use signing link for one customer. Uses one credit on trial plans.

### Example

* Bearer Authentication (bearerAuth):

```python
import addressproofs
from addressproofs.models.create_verification_request import CreateVerificationRequest
from addressproofs.models.verification import Verification
from addressproofs.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://addressproofs.com/api/v1
# See configuration.py for a list of all supported configuration parameters.
configuration = addressproofs.Configuration(
    host = "https://addressproofs.com/api/v1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: bearerAuth
configuration = addressproofs.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with addressproofs.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = addressproofs.VerificationsApi(api_client)
    create_verification_request = addressproofs.CreateVerificationRequest() # CreateVerificationRequest | 

    try:
        # Create a verification
        api_response = api_instance.create_verification(create_verification_request)
        print("The response of VerificationsApi->create_verification:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VerificationsApi->create_verification: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_verification_request** | [**CreateVerificationRequest**](CreateVerificationRequest.md)|  | 

### Return type

[**Verification**](Verification.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Created |  -  |
**400** | Invalid request: a parameter is missing or wrong (see error.param). |  -  |
**401** | Missing, malformed or revoked API key. |  -  |
**402** | Free verifications are used up (credits_exhausted). |  -  |
**403** | The organization is suspended (account_suspended), or the API key&#39;s access level is too low for this call (insufficient_scope): read keys can only GET, and customer erase, close, reopen and restore need an admin key. |  -  |
**429** | Too many requests (rate_limited). Retry after a minute. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_verification**
> Verification get_verification(id)

Get a verification

### Example

* Bearer Authentication (bearerAuth):

```python
import addressproofs
from addressproofs.models.verification import Verification
from addressproofs.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://addressproofs.com/api/v1
# See configuration.py for a list of all supported configuration parameters.
configuration = addressproofs.Configuration(
    host = "https://addressproofs.com/api/v1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: bearerAuth
configuration = addressproofs.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with addressproofs.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = addressproofs.VerificationsApi(api_client)
    id = 'ver_3kQ9mT2xLp8VwR4nYc6b' # str | The verification id (ver_…).

    try:
        # Get a verification
        api_response = api_instance.get_verification(id)
        print("The response of VerificationsApi->get_verification:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VerificationsApi->get_verification: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The verification id (ver_…). | 

### Return type

[**Verification**](Verification.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**401** | Missing, malformed or revoked API key. |  -  |
**403** | The organization is suspended (account_suspended), or the API key&#39;s access level is too low for this call (insufficient_scope): read keys can only GET, and customer erase, close, reopen and restore need an admin key. |  -  |
**404** | No such verification for this organization. |  -  |
**429** | Too many requests (rate_limited). Retry after a minute. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_verification_evidence**
> EvidenceBundle get_verification_evidence(id)

Get the signed evidence bundle

A JSON record of the check, signed with Ed25519. Verify it against the keys at `/.well-known/jwks.json` (see the evidence docs).

### Example

* Bearer Authentication (bearerAuth):

```python
import addressproofs
from addressproofs.models.evidence_bundle import EvidenceBundle
from addressproofs.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://addressproofs.com/api/v1
# See configuration.py for a list of all supported configuration parameters.
configuration = addressproofs.Configuration(
    host = "https://addressproofs.com/api/v1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: bearerAuth
configuration = addressproofs.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with addressproofs.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = addressproofs.VerificationsApi(api_client)
    id = 'ver_3kQ9mT2xLp8VwR4nYc6b' # str | The verification id (ver_…).

    try:
        # Get the signed evidence bundle
        api_response = api_instance.get_verification_evidence(id)
        print("The response of VerificationsApi->get_verification_evidence:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VerificationsApi->get_verification_evidence: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The verification id (ver_…). | 

### Return type

[**EvidenceBundle**](EvidenceBundle.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**401** | Missing, malformed or revoked API key. |  -  |
**403** | The organization is suspended (account_suspended), or the API key&#39;s access level is too low for this call (insufficient_scope): read keys can only GET, and customer erase, close, reopen and restore need an admin key. |  -  |
**404** | No such verification for this organization. |  -  |
**429** | Too many requests (rate_limited). Retry after a minute. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_verification_screenshot**
> bytes get_verification_screenshot(id)

Download the customer's screenshot

For screenshot proofs only. The image as uploaded (JPEG, PNG or WebP); its SHA-256 is in the `X-Content-SHA256` header and in the evidence bundle.

### Example

* Bearer Authentication (bearerAuth):

```python
import addressproofs
from addressproofs.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://addressproofs.com/api/v1
# See configuration.py for a list of all supported configuration parameters.
configuration = addressproofs.Configuration(
    host = "https://addressproofs.com/api/v1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: bearerAuth
configuration = addressproofs.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with addressproofs.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = addressproofs.VerificationsApi(api_client)
    id = 'ver_3kQ9mT2xLp8VwR4nYc6b' # str | The verification id (ver_…).

    try:
        # Download the customer's screenshot
        api_response = api_instance.get_verification_screenshot(id)
        print("The response of VerificationsApi->get_verification_screenshot:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VerificationsApi->get_verification_screenshot: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The verification id (ver_…). | 

### Return type

**bytes**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: image/jpeg, image/png, image/webp, application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The image. |  * X-Content-SHA256 - Hex SHA-256 of the image. <br>  |
**401** | Missing, malformed or revoked API key. |  -  |
**403** | The organization is suspended (account_suspended), or the API key&#39;s access level is too low for this call (insufficient_scope): read keys can only GET, and customer erase, close, reopen and restore need an admin key. |  -  |
**404** | No such verification for this organization. |  -  |
**429** | Too many requests (rate_limited). Retry after a minute. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_verifications**
> VerificationList list_verifications(status=status, customer_ref=customer_ref, limit=limit, cursor=cursor)

List verifications

Newest first. Use `next_cursor` as `cursor` for the next page.

### Example

* Bearer Authentication (bearerAuth):

```python
import addressproofs
from addressproofs.models.verification_list import VerificationList
from addressproofs.models.verification_status import VerificationStatus
from addressproofs.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://addressproofs.com/api/v1
# See configuration.py for a list of all supported configuration parameters.
configuration = addressproofs.Configuration(
    host = "https://addressproofs.com/api/v1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: bearerAuth
configuration = addressproofs.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with addressproofs.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = addressproofs.VerificationsApi(api_client)
    status = addressproofs.VerificationStatus() # VerificationStatus |  (optional)
    customer_ref = 'customer_ref_example' # str |  (optional)
    limit = 25 # int |  (optional) (default to 25)
    cursor = 'cursor_example' # str |  (optional)

    try:
        # List verifications
        api_response = api_instance.list_verifications(status=status, customer_ref=customer_ref, limit=limit, cursor=cursor)
        print("The response of VerificationsApi->list_verifications:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VerificationsApi->list_verifications: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **status** | [**VerificationStatus**](.md)|  | [optional] 
 **customer_ref** | **str**|  | [optional] 
 **limit** | **int**|  | [optional] [default to 25]
 **cursor** | **str**|  | [optional] 

### Return type

[**VerificationList**](VerificationList.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Invalid request: a parameter is missing or wrong (see error.param). |  -  |
**401** | Missing, malformed or revoked API key. |  -  |
**403** | The organization is suspended (account_suspended), or the API key&#39;s access level is too low for this call (insufficient_scope): read keys can only GET, and customer erase, close, reopen and restore need an admin key. |  -  |
**429** | Too many requests (rate_limited). Retry after a minute. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **review_verification**
> Verification review_verification(id, review_request)

Approve or reject a verification that needs review

For `needs_review` (and `awaiting_payment`) verifications: approving makes it `verified`, rejecting makes it `failed`. A rejection needs a note.

### Example

* Bearer Authentication (bearerAuth):

```python
import addressproofs
from addressproofs.models.review_request import ReviewRequest
from addressproofs.models.verification import Verification
from addressproofs.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://addressproofs.com/api/v1
# See configuration.py for a list of all supported configuration parameters.
configuration = addressproofs.Configuration(
    host = "https://addressproofs.com/api/v1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: bearerAuth
configuration = addressproofs.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with addressproofs.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = addressproofs.VerificationsApi(api_client)
    id = 'ver_3kQ9mT2xLp8VwR4nYc6b' # str | The verification id (ver_…).
    review_request = addressproofs.ReviewRequest() # ReviewRequest | 

    try:
        # Approve or reject a verification that needs review
        api_response = api_instance.review_verification(id, review_request)
        print("The response of VerificationsApi->review_verification:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VerificationsApi->review_verification: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The verification id (ver_…). | 
 **review_request** | [**ReviewRequest**](ReviewRequest.md)|  | 

### Return type

[**Verification**](Verification.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Invalid request: a parameter is missing or wrong (see error.param). |  -  |
**401** | Missing, malformed or revoked API key. |  -  |
**403** | The organization is suspended (account_suspended), or the API key&#39;s access level is too low for this call (insufficient_scope): read keys can only GET, and customer erase, close, reopen and restore need an admin key. |  -  |
**404** | No such verification for this organization. |  -  |
**409** | The verification can&#39;t be reviewed in its current status (conflict). |  -  |
**429** | Too many requests (rate_limited). Retry after a minute. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

