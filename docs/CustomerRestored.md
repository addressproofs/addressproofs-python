# CustomerRestored


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**customer_ref** | **str** |  | 
**restored_verifications** | **int** |  | 

## Example

```python
from addressproofs.models.customer_restored import CustomerRestored

# TODO update the JSON string below
json = "{}"
# create an instance of CustomerRestored from a JSON string
customer_restored_instance = CustomerRestored.from_json(json)
# print the JSON string representation of the object
print(CustomerRestored.to_json())

# convert the object into a dict
customer_restored_dict = customer_restored_instance.to_dict()
# create an instance of CustomerRestored from a dict
customer_restored_from_dict = CustomerRestored.from_dict(customer_restored_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


