# addressproofs.CustomersApi

All URIs are relative to *https://addressproofs.com/api/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**close_customer**](CustomersApi.md#close_customer) | **POST** /customers/close | Record that a customer relationship ended
[**erase_customer**](CustomersApi.md#erase_customer) | **POST** /customers/erase | Erase a customer&#39;s records
[**reopen_customer**](CustomersApi.md#reopen_customer) | **POST** /customers/reopen | Undo a customer closure
[**restore_customer**](CustomersApi.md#restore_customer) | **POST** /customers/restore | Restore an erased customer&#39;s records


# **close_customer**
> CustomerClosure close_customer(close_customer_request)

Record that a customer relationship ended

Starts the retention period for organizations whose rule counts from the end of the relationship.

### Example

* Bearer Authentication (bearerAuth):

```python
import addressproofs
from addressproofs.models.close_customer_request import CloseCustomerRequest
from addressproofs.models.customer_closure import CustomerClosure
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
    api_instance = addressproofs.CustomersApi(api_client)
    close_customer_request = addressproofs.CloseCustomerRequest() # CloseCustomerRequest | 

    try:
        # Record that a customer relationship ended
        api_response = api_instance.close_customer(close_customer_request)
        print("The response of CustomersApi->close_customer:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CustomersApi->close_customer: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **close_customer_request** | [**CloseCustomerRequest**](CloseCustomerRequest.md)|  | 

### Return type

[**CustomerClosure**](CustomerClosure.md)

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
**429** | Too many requests (rate_limited). Retry after a minute. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **erase_customer**
> CustomerErased erase_customer(customer_ref_request)

Erase a customer's records

Hides every verification for the customer now and deletes them for good after `purged_after_days`; restore undoes it until then. Refused while the organization has a retention hold.

### Example

* Bearer Authentication (bearerAuth):

```python
import addressproofs
from addressproofs.models.customer_erased import CustomerErased
from addressproofs.models.customer_ref_request import CustomerRefRequest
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
    api_instance = addressproofs.CustomersApi(api_client)
    customer_ref_request = addressproofs.CustomerRefRequest() # CustomerRefRequest | 

    try:
        # Erase a customer's records
        api_response = api_instance.erase_customer(customer_ref_request)
        print("The response of CustomersApi->erase_customer:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CustomersApi->erase_customer: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **customer_ref_request** | [**CustomerRefRequest**](CustomerRefRequest.md)|  | 

### Return type

[**CustomerErased**](CustomerErased.md)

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
**409** | The organization has a retention hold (conflict). |  -  |
**429** | Too many requests (rate_limited). Retry after a minute. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **reopen_customer**
> CustomerReopened reopen_customer(customer_ref_request)

Undo a customer closure

### Example

* Bearer Authentication (bearerAuth):

```python
import addressproofs
from addressproofs.models.customer_ref_request import CustomerRefRequest
from addressproofs.models.customer_reopened import CustomerReopened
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
    api_instance = addressproofs.CustomersApi(api_client)
    customer_ref_request = addressproofs.CustomerRefRequest() # CustomerRefRequest | 

    try:
        # Undo a customer closure
        api_response = api_instance.reopen_customer(customer_ref_request)
        print("The response of CustomersApi->reopen_customer:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CustomersApi->reopen_customer: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **customer_ref_request** | [**CustomerRefRequest**](CustomerRefRequest.md)|  | 

### Return type

[**CustomerReopened**](CustomerReopened.md)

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
**429** | Too many requests (rate_limited). Retry after a minute. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **restore_customer**
> CustomerRestored restore_customer(customer_ref_request)

Restore an erased customer's records

Within the purge window after an erase.

### Example

* Bearer Authentication (bearerAuth):

```python
import addressproofs
from addressproofs.models.customer_ref_request import CustomerRefRequest
from addressproofs.models.customer_restored import CustomerRestored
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
    api_instance = addressproofs.CustomersApi(api_client)
    customer_ref_request = addressproofs.CustomerRefRequest() # CustomerRefRequest | 

    try:
        # Restore an erased customer's records
        api_response = api_instance.restore_customer(customer_ref_request)
        print("The response of CustomersApi->restore_customer:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CustomersApi->restore_customer: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **customer_ref_request** | [**CustomerRefRequest**](CustomerRefRequest.md)|  | 

### Return type

[**CustomerRestored**](CustomerRestored.md)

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
**429** | Too many requests (rate_limited). Retry after a minute. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

