# TestPayment


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**chain** | **str** |  | [optional] 
**chain_id** | **int** |  | [optional] 
**to** | **str** | Your deposit address. | [optional] 
**memo** | **str** |  | [optional] 
**amount** | **str** | The exact amount asked for. | [optional] 
**amount_base_units** | **str** |  | [optional] 
**var_from** | **str** | The customer&#39;s address. | [optional] 
**txid** | **str** |  | [optional] 
**deadline** | **datetime** |  | [optional] 
**found** | [**TestPaymentFound**](TestPaymentFound.md) |  | [optional] 

## Example

```python
from addressproofs.models.test_payment import TestPayment

# TODO update the JSON string below
json = "{}"
# create an instance of TestPayment from a JSON string
test_payment_instance = TestPayment.from_json(json)
# print the JSON string representation of the object
print(TestPayment.to_json())

# convert the object into a dict
test_payment_dict = test_payment_instance.to_dict()
# create an instance of TestPayment from a dict
test_payment_from_dict = TestPayment.from_dict(test_payment_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


