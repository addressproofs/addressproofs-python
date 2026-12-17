# CreateVerificationRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**customer_ref** | **str** | Your reference for the customer: 1-64 characters from A-Z a-z 0-9 . _ : @ / -. Shown to the customer and signed in the statement; don&#39;t put personal data in it. | 
**chain** | **str** | Skip the chain picker and only accept proofs for this chain: a chain id (bitcoin, solana, cosmos-hub, lightning), a ticker (btc, sol), evm, an EVM network (base, arbitrum) or evm:&lt;chainId&gt;. A proof for another chain is refused; any EVM network satisfies an EVM chain. | [optional] 
**expected_address** | **str** | If set, a proof for any other address fails. | [optional] 
**redirect_url** | **str** | Where the signing page sends the customer afterwards. https only (http only for localhost). | [optional] 
**metadata** | **Dict[str, object]** | Your own data, returned as is. At most 4 KB of JSON. | [optional] 
**statement_note** | **str** | A short note added to the signed statement: up to 140 printable ASCII characters, without { }. | [optional] 
**expires_in_minutes** | **int** | How long the link stays open (default: the organization&#39;s setting). | [optional] 
**language** | **str** | The signing page&#39;s language (default: the customer&#39;s browser). | [optional] 

## Example

```python
from addressproofs.models.create_verification_request import CreateVerificationRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CreateVerificationRequest from a JSON string
create_verification_request_instance = CreateVerificationRequest.from_json(json)
# print the JSON string representation of the object
print(CreateVerificationRequest.to_json())

# convert the object into a dict
create_verification_request_dict = create_verification_request_instance.to_dict()
# create an instance of CreateVerificationRequest from a dict
create_verification_request_from_dict = CreateVerificationRequest.from_dict(create_verification_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


