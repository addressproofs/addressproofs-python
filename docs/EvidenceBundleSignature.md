# EvidenceBundleSignature


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**algorithm** | **str** |  | [optional] 
**key_id** | **str** |  | [optional] 
**keys_url** | **str** |  | [optional] 
**signed_content** | **str** |  | [optional] 
**value** | **str** |  | [optional] 

## Example

```python
from addressproofs.models.evidence_bundle_signature import EvidenceBundleSignature

# TODO update the JSON string below
json = "{}"
# create an instance of EvidenceBundleSignature from a JSON string
evidence_bundle_signature_instance = EvidenceBundleSignature.from_json(json)
# print the JSON string representation of the object
print(EvidenceBundleSignature.to_json())

# convert the object into a dict
evidence_bundle_signature_dict = evidence_bundle_signature_instance.to_dict()
# create an instance of EvidenceBundleSignature from a dict
evidence_bundle_signature_from_dict = EvidenceBundleSignature.from_dict(evidence_bundle_signature_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


