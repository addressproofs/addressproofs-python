# CustomerReopened


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**customer_ref** | **str** |  | 
**reopened** | **bool** | False if the customer wasn&#39;t closed. | 

## Example

```python
from addressproofs.models.customer_reopened import CustomerReopened

# TODO update the JSON string below
json = "{}"
# create an instance of CustomerReopened from a JSON string
customer_reopened_instance = CustomerReopened.from_json(json)
# print the JSON string representation of the object
print(CustomerReopened.to_json())

# convert the object into a dict
customer_reopened_dict = customer_reopened_instance.to_dict()
# create an instance of CustomerReopened from a dict
customer_reopened_from_dict = CustomerReopened.from_dict(customer_reopened_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


