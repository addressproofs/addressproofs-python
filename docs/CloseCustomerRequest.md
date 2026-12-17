# CloseCustomerRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**customer_ref** | **str** | Your reference for the customer: 1-64 characters from A-Z a-z 0-9 . _ : @ / -. Shown to the customer and signed in the statement; don&#39;t put personal data in it. | 
**closed_on** | **date** | The day the relationship ended (YYYY-MM-DD); default today. Not in the future. | [optional] 

## Example

```python
from addressproofs.models.close_customer_request import CloseCustomerRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CloseCustomerRequest from a JSON string
close_customer_request_instance = CloseCustomerRequest.from_json(json)
# print the JSON string representation of the object
print(CloseCustomerRequest.to_json())

# convert the object into a dict
close_customer_request_dict = close_customer_request_instance.to_dict()
# create an instance of CloseCustomerRequest from a dict
close_customer_request_from_dict = CloseCustomerRequest.from_dict(close_customer_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


