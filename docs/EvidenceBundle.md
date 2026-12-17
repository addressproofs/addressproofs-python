# EvidenceBundle

Signed record of one verification. Verify `signature` over the canonical JSON of every field except `digest` and `signature` (see the evidence docs).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**object** | **str** |  | [optional] 
**version** | **int** |  | [optional] 
**organization** | **str** |  | [optional] 
**verification** | **Dict[str, object]** |  | [optional] 
**issued_at** | **datetime** |  | [optional] 
**expires_at** | **datetime** |  | [optional] 
**submitted_at** | **datetime** |  | [optional] 
**completed_at** | **datetime** |  | [optional] 
**subject** | **Dict[str, object]** |  | [optional] 
**statement** | **str** |  | [optional] 
**proof_as_received** | **Dict[str, object]** |  | [optional] 
**verification_result** | **Dict[str, object]** |  | [optional] 
**failure_reason** | **str** |  | [optional] 
**server_time** | **datetime** |  | [optional] 
**digest** | [**EvidenceBundleDigest**](EvidenceBundleDigest.md) |  | [optional] 
**signature** | [**EvidenceBundleSignature**](EvidenceBundleSignature.md) |  | [optional] 

## Example

```python
from addressproofs.models.evidence_bundle import EvidenceBundle

# TODO update the JSON string below
json = "{}"
# create an instance of EvidenceBundle from a JSON string
evidence_bundle_instance = EvidenceBundle.from_json(json)
# print the JSON string representation of the object
print(EvidenceBundle.to_json())

# convert the object into a dict
evidence_bundle_dict = evidence_bundle_instance.to_dict()
# create an instance of EvidenceBundle from a dict
evidence_bundle_from_dict = EvidenceBundle.from_dict(evidence_bundle_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


