# TestPaymentFound


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**txid** | **str** |  | [optional] 
**confirmations** | **int** |  | [optional] 
**block_time** | **datetime** |  | [optional] 

## Example

```python
from addressproofs.models.test_payment_found import TestPaymentFound

# TODO update the JSON string below
json = "{}"
# create an instance of TestPaymentFound from a JSON string
test_payment_found_instance = TestPaymentFound.from_json(json)
# print the JSON string representation of the object
print(TestPaymentFound.to_json())

# convert the object into a dict
test_payment_found_dict = test_payment_found_instance.to_dict()
# create an instance of TestPaymentFound from a dict
test_payment_found_from_dict = TestPaymentFound.from_dict(test_payment_found_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


