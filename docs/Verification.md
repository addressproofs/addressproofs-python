# Verification


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**object** | **str** |  | 
**status** | [**VerificationStatus**](VerificationStatus.md) |  | 
**customer_ref** | **str** |  | 
**chain** | **str** |  | [optional] 
**expected_address** | **str** |  | [optional] 
**url** | **str** | The signing link to send to the customer, while pending. Single-use. Always null for read-only keys and in webhooks, since the link authorizes submitting a proof. It points to the shared signing page (verify.addressproofs.com) or to the organization&#39;s own signing domain. | [optional] 
**redirect_url** | **str** |  | [optional] 
**metadata** | **Dict[str, object]** |  | [optional] 
**created_at** | **datetime** |  | 
**expires_at** | **datetime** |  | 
**submitted_at** | **datetime** |  | [optional] 
**completed_at** | **datetime** |  | [optional] 
**address** | **str** | The proven address, once submitted. | [optional] 
**wire_chain** | **str** | The chain the proof is for, e.g. BTC-mainnet, ETH-mainnet. | [optional] 
**signature_format** | **str** | How it was proven, e.g. eip191, bip137, bip322-simple, ton-proof, test-payment, screenshot, declaration. | [optional] 
**method** | **str** | How the customer proved it, e.g. wallet, walletconnect, hardware, air-gapped, multisig, xpub, test-payment, screenshot, declaration. | [optional] 
**wallet** | **str** | The wallet or device name, as reported. | [optional] 
**proves** | **str** | What the proof shows: control means the customer can move funds, view_only means they can see payments to the address but not spend from it, and null means nothing is proven yet (or the verification failed, expired or was canceled). | [optional] 
**statement** | **str** | The exact statement the customer signed. | [optional] 
**checks** | **List[str]** | What the server verified. | [optional] 
**on_chain_checks** | **List[str]** | Checks that depend on the chain&#39;s state, for you to confirm where relevant. | [optional] 
**xpub** | [**VerificationXpub**](VerificationXpub.md) |  | [optional] 
**failure_reason** | **str** |  | [optional] 
**statement_note** | **str** |  | [optional] 
**language** | **str** |  | [optional] 
**ai_review** | [**AiReview**](AiReview.md) |  | [optional] 
**test_payment** | [**TestPayment**](TestPayment.md) |  | [optional] 
**review** | [**Review**](Review.md) |  | [optional] 

## Example

```python
from addressproofs.models.verification import Verification

# TODO update the JSON string below
json = "{}"
# create an instance of Verification from a JSON string
verification_instance = Verification.from_json(json)
# print the JSON string representation of the object
print(Verification.to_json())

# convert the object into a dict
verification_dict = verification_instance.to_dict()
# create an instance of Verification from a dict
verification_from_dict = Verification.from_dict(verification_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


