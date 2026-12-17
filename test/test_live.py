# Live check against a running AddressProofs (hand-written; kept on regeneration).
#   ADDRESSPROOFS_API_KEY=ap_live_… ADDRESSPROOFS_BASE_URL=https://addressproofs.com/api/v1 python test/test_live.py
import os
import time

import addressproofs
from addressproofs.exceptions import ApiException

config = addressproofs.Configuration(
    host=os.environ.get("ADDRESSPROOFS_BASE_URL", "https://addressproofs.com/api/v1"),
    access_token=os.environ["ADDRESSPROOFS_API_KEY"],
)
ref = f"sdk-py-{int(time.time())}"
with addressproofs.ApiClient(config) as client:
    verifications = addressproofs.VerificationsApi(client)
    customers = addressproofs.CustomersApi(client)
    created = verifications.create_verification(
        addressproofs.CreateVerificationRequest(customer_ref=ref, chain="bitcoin", statement_note="SDK test")
    )
    print("created", created.status, "with url" if created.url else "no url")
    fetched = verifications.get_verification(created.id)
    print("fetched", fetched.id == created.id, fetched.customer_ref == ref)
    listed = verifications.list_verifications(customer_ref=ref, limit=5)
    print("listed", len(listed.data), listed.has_more)
    print("canceled", verifications.cancel_verification(created.id).status)
    try:
        verifications.cancel_verification(created.id)
    except ApiException as e:
        print("second cancel", e.status)
    closed = customers.close_customer(addressproofs.CloseCustomerRequest(customer_ref=ref))
    print("closed", closed.customer_ref == ref, closed.closed_at is not None)
    print("reopened", customers.reopen_customer(addressproofs.CustomerRefRequest(customer_ref=ref)).reopened)
