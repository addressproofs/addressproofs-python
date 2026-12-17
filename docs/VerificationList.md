# VerificationList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**object** | **str** |  | 
**data** | [**List[Verification]**](Verification.md) |  | 
**has_more** | **bool** |  | 
**next_cursor** | **str** |  | [optional] 

## Example

```python
from addressproofs.models.verification_list import VerificationList

# TODO update the JSON string below
json = "{}"
# create an instance of VerificationList from a JSON string
verification_list_instance = VerificationList.from_json(json)
# print the JSON string representation of the object
print(VerificationList.to_json())

# convert the object into a dict
verification_list_dict = verification_list_instance.to_dict()
# create an instance of VerificationList from a dict
verification_list_from_dict = VerificationList.from_dict(verification_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


