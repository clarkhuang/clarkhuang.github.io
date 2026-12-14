# Scan purchases and track food

[SE 601](index.md) · [Run a sample receipt](replay.md) · [Home equipment](systems.md)

A receipt lists two cartons of milk. You scan both cartons as you put them away. How many should the fridge show? Two. The receipt describes the purchase and the scans confirm it. Treating them as separate deliveries would double the stock.

## Set up a receiving station

Start with [Grocy](https://grocy.info/) on a local server and [Barcode Buddy](https://github.com/Forceu/barcodebuddy-documentation/blob/master/docs/usage.rst) in purchase mode. A USB keyboard scanner such as the [Zebra DS2208](https://www.zebra.com/content/dam/support-dam/en/documentation/unrestricted/guide/product/ds2208-qsg-en.pdf) can send codes to a focused input on a small computer. A Raspberry Pi, hands-free stand, scale, touchscreen and overhead camera are optional. Accept digits and expected code formats only. Never open a scanned URL or run a QR payload.

1. Start a shopping trip with a unique receipt ID. Use local OCR such as PaddleOCR to propose store, date, item descriptions, quantities, prices, discounts, tax and total. Reconcile the total before forwarding a summary to Finance. Keep payment details out of inventory.
2. Match a scan against a local product catalog. A retail barcode usually identifies a product type. It rarely supplies the price paid, expiration date or number already on the shelf. Confirm pack size, units and storage location. For an unknown code, create a reviewed local mapping. An optional offline product dataset needs its own license review.
3. Give every physical scan a unique event ID. A retry keeps its old ID. A second carton has the same product code and a new event ID. For loose produce, subtract the empty container weight and confirm the variety and unit.
4. Reconcile each receipt line once. Hold missing, substituted or excess items for review. Post confirmed quantities to one stock ledger. Record consumption, returns, transfers and spoilage separately. A transfer from freezer to fridge changes location without adding another unit.

## See inside the refrigerator and freezer

Start with a camera outside the opening aimed at the transfer area. Trigger a short observation when the door opens, and compare it with the last clear view. Test a shelf camera separately. For a drawer freezer, use a labeled bin and a scale to catch changes that a camera misses. Keep the computer and power supply outside the compartment.

Check the entire assembly for its rated operating and startup temperature, condensation, food-area suitability and cleaning requirements. Frost can obscure a lens. Do not drill into the appliance or pinch cables through its seal. Use an approved removable installation or keep the camera external. Maintain independent temperature alarms.

For the lab, move a yogurt behind a box, remove one carton and add an opaque container. Mark a hidden item as unobserved. Ask for confirmation on the container. A photo cannot establish food safety. Treat dates as label information and keep inferred amounts separate from verified counts.

## Extend the ledger

| Record | Useful fields | Next action |
|---|---|---|
| Food lot | Product, amount, unit, location, label date, confidence | Suggest meals from confirmed ingredients and draft a shopping list |
| Consumable | Detergent, filter, pet food, batteries, remaining quantity | Flag a reorder after a confirmed threshold crossing |
| Durable item | Internal QR label, location, receipt reference, warranty | Find the manual or open a maintenance ticket |
| Supplies | Paint code, spare part, emergency stock, inspection date | Check stock before buying another package |

Keep grocery suggestions separate from orders. Ask the operator to review substitutions, quantities and spending before any purchase. In this course every order stays a draft. Use a fictional receipt and discard the image after reconciliation.
