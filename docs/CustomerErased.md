# CustomerErased


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**customer_ref** | **str** |  | 
**deleted_verifications** | **int** |  | 
**purged_after_days** | **int** |  | 

## Example

```python
from addressproofs.models.customer_erased import CustomerErased

# TODO update the JSON string below
json = "{}"
# create an instance of CustomerErased from a JSON string
customer_erased_instance = CustomerErased.from_json(json)
# print the JSON string representation of the object
print(CustomerErased.to_json())

# convert the object into a dict
customer_erased_dict = customer_erased_instance.to_dict()
# create an instance of CustomerErased from a dict
customer_erased_from_dict = CustomerErased.from_dict(customer_erased_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


