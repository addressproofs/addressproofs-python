# EvidenceBundleDigest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**algorithm** | **str** |  | [optional] 
**canonicalization** | **str** |  | [optional] 
**value** | **str** |  | [optional] 

## Example

```python
from addressproofs.models.evidence_bundle_digest import EvidenceBundleDigest

# TODO update the JSON string below
json = "{}"
# create an instance of EvidenceBundleDigest from a JSON string
evidence_bundle_digest_instance = EvidenceBundleDigest.from_json(json)
# print the JSON string representation of the object
print(EvidenceBundleDigest.to_json())

# convert the object into a dict
evidence_bundle_digest_dict = evidence_bundle_digest_instance.to_dict()
# create an instance of EvidenceBundleDigest from a dict
evidence_bundle_digest_from_dict = EvidenceBundleDigest.from_dict(evidence_bundle_digest_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


