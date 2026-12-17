# CustomerClosure


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**customer_ref** | **str** |  | 
**closed_at** | **datetime** |  | 
**delete_after** | **datetime** | When the records become due for deletion under your retention rule; null if the rule doesn&#39;t count from closure. | [optional] 

## Example

```python
from addressproofs.models.customer_closure import CustomerClosure

# TODO update the JSON string below
json = "{}"
# create an instance of CustomerClosure from a JSON string
customer_closure_instance = CustomerClosure.from_json(json)
# print the JSON string representation of the object
print(CustomerClosure.to_json())

# convert the object into a dict
customer_closure_dict = customer_closure_instance.to_dict()
# create an instance of CustomerClosure from a dict
customer_closure_from_dict = CustomerClosure.from_dict(customer_closure_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


