# VerificationXpub

Whole-wallet proofs: the extended public key and the path that signed.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**key** | **str** |  | [optional] 
**path** | **str** |  | [optional] 

## Example

```python
from addressproofs.models.verification_xpub import VerificationXpub

# TODO update the JSON string below
json = "{}"
# create an instance of VerificationXpub from a JSON string
verification_xpub_instance = VerificationXpub.from_json(json)
# print the JSON string representation of the object
print(VerificationXpub.to_json())

# convert the object into a dict
verification_xpub_dict = verification_xpub_instance.to_dict()
# create an instance of VerificationXpub from a dict
verification_xpub_from_dict = VerificationXpub.from_dict(verification_xpub_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


