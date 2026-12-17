# WebhookEvent

The body POSTed to your webhook endpoint. Check the AddressProofs-Signature header before trusting it.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The delivery id (whd_…); retries keep it, so use it to ignore duplicates. | 
**type** | [**WebhookEventType**](WebhookEventType.md) |  | 
**created** | **int** | Unix seconds. | 
**data** | [**WebhookEventData**](WebhookEventData.md) |  | 

## Example

```python
from addressproofs.models.webhook_event import WebhookEvent

# TODO update the JSON string below
json = "{}"
# create an instance of WebhookEvent from a JSON string
webhook_event_instance = WebhookEvent.from_json(json)
# print the JSON string representation of the object
print(WebhookEvent.to_json())

# convert the object into a dict
webhook_event_dict = webhook_event_instance.to_dict()
# create an instance of WebhookEvent from a dict
webhook_event_from_dict = WebhookEvent.from_dict(webhook_event_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


