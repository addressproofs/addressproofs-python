# AiReviewApp


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**kind** | **str** |  | [optional] 
**note** | **str** |  | [optional] 

## Example

```python
from addressproofs.models.ai_review_app import AiReviewApp

# TODO update the JSON string below
json = "{}"
# create an instance of AiReviewApp from a JSON string
ai_review_app_instance = AiReviewApp.from_json(json)
# print the JSON string representation of the object
print(AiReviewApp.to_json())

# convert the object into a dict
ai_review_app_dict = ai_review_app_instance.to_dict()
# create an instance of AiReviewApp from a dict
ai_review_app_from_dict = AiReviewApp.from_dict(ai_review_app_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


