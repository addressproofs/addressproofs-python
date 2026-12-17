# CustomerRefRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**customer_ref** | **str** | Your reference for the customer: 1-64 characters from A-Z a-z 0-9 . _ : @ / -. Shown to the customer and signed in the statement; don&#39;t put personal data in it. | 

## Example

```python
from addressproofs.models.customer_ref_request import CustomerRefRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CustomerRefRequest from a JSON string
customer_ref_request_instance = CustomerRefRequest.from_json(json)
# print the JSON string representation of the object
print(CustomerRefRequest.to_json())

# convert the object into a dict
customer_ref_request_dict = customer_ref_request_instance.to_dict()
# create an instance of CustomerRefRequest from a dict
customer_ref_request_from_dict = CustomerRefRequest.from_dict(customer_ref_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


