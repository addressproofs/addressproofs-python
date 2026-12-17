# AiReviewFindings


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**wallet_app** | **str** |  | [optional] 
**app_kind** | **str** |  | [optional] 
**addresses_visible** | **List[str]** |  | [optional] 
**declared_address_shown** | **str** |  | [optional] 
**code_shown** | **bool** |  | [optional] 
**editing_signs** | **List[str]** |  | [optional] 
**assessment** | **str** |  | [optional] 
**summary** | **str** |  | [optional] 

## Example

```python
from addressproofs.models.ai_review_findings import AiReviewFindings

# TODO update the JSON string below
json = "{}"
# create an instance of AiReviewFindings from a JSON string
ai_review_findings_instance = AiReviewFindings.from_json(json)
# print the JSON string representation of the object
print(AiReviewFindings.to_json())

# convert the object into a dict
ai_review_findings_dict = ai_review_findings_instance.to_dict()
# create an instance of AiReviewFindings from a dict
ai_review_findings_from_dict = AiReviewFindings.from_dict(ai_review_findings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


