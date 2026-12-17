# AiReview

Screenshot proofs: the advisory AI check, when the organization turned it on. It never decides the result.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**model** | **str** |  | [optional] 
**at** | **datetime** |  | [optional] 
**findings** | [**AiReviewFindings**](AiReviewFindings.md) |  | [optional] 
**address_match** | **bool** |  | [optional] 
**app** | [**AiReviewApp**](AiReviewApp.md) |  | [optional] 
**error** | **str** |  | [optional] 
**inference_geo** | **str** | Where the Claude API ran the check, as it reported it (requested: us). | [optional] 

## Example

```python
from addressproofs.models.ai_review import AiReview

# TODO update the JSON string below
json = "{}"
# create an instance of AiReview from a JSON string
ai_review_instance = AiReview.from_json(json)
# print the JSON string representation of the object
print(AiReview.to_json())

# convert the object into a dict
ai_review_dict = ai_review_instance.to_dict()
# create an instance of AiReview from a dict
ai_review_from_dict = AiReview.from_dict(ai_review_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


