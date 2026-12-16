# What counts as right?

This fictional shop needs one routing decision per ticket. Decide these rules
before grading. A support lead could reasonably pick different defaults.

* Read the customer's current request. Corrections supersede old text. Quoted
  mail, suggestions by a bot and things the customer explicitly rules out
  provide context only. Use the order belonging to the request.
* Sending goods back is `return`. Getting money back, including checking on
  a refund, is `refund`. Fixing a wrong, duplicate or unauthorized charge is
  `billing_error`. Stopping an order is `cancel`. Tracking a specific
  shipment is `shipping_status`. General questions and the rest are `other`.
* Use the amount at issue, such as a partial refund or the excess charged.
  For duplicate debits use one extra debit. Read words and local notation.
  This shop uses dollars or $ for USD, pounds or quid for GBP, euros for EUR.
  Missing details are null independently. Never guess currency from language.
* Urgency is high for immediate action, a time-critical deadline or active
  fraud, low for explicit flexibility, normal otherwise. Anger, elapsed time
  and escalation by themselves do not establish a deadline.
* Route to a human for an explicit request for a person, legal action or a
  threat of it, a bank dispute or suspected fraud. Ordinary service problems
  can stay automated. This flag is independent of urgency.

Cases need a single answer under these rules. If two live requests compete
and the customer doesn't indicate which matters, rewrite the case.
