---
title: "Can You Buy Flag? — SQL Injection and Checkout Logic"
published: 2026-11-29
description: "A checkout accepted manipulated product lookups and applied a voucher to an unintended purchase."
category: N0v4CTF 2026
tags: [Web Security, N0v4CTF 2026, SQL Injection, Business Logic]
image: "/assets/writeups/n0v4ctf-2026/can-you-buy-flag-brief.png"
lang: en
---

## Challenge

Can You Buy Flag? was a N0v4CTF 2026 web challenge about a store with a coin balance and a voucher system. The account started with too few coins to buy the target product at its listed price.

![Can You Buy Flag? challenge briefing.](/assets/writeups/n0v4ctf-2026/can-you-buy-flag-brief.png)

## Findings

The checkout had two separate trust problems. User input could change which database record the product lookup selected, and the voucher flow allowed a discount to carry over to an unintended purchase.

![The Race Store interface showing the coin balance, product prices, and voucher form.](/assets/writeups/n0v4ctf-2026/can-you-buy-flag-store.png)

The application returned an insufficient balance error after resolving a product record. That response helped distinguish a successful lookup from a successful checkout.

![Burp Suite shows that the store rejected the purchase because the account had too few coins.](/assets/writeups/n0v4ctf-2026/can-you-buy-flag-burp-balance-response.png)

A separate response confirmed that the store had issued a short-lived voucher.

![Burp Suite shows a successful voucher response with a discount amount and expiration.](/assets/writeups/n0v4ctf-2026/can-you-buy-flag-burp-voucher-response.png)

## Defensive Takeaways

Use parameterized queries and validate product identifiers before querying the database. At checkout, compute the price from server-owned records and bind each voucher to the intended cart and product. Validate and redeem the voucher in the same database transaction as the purchase.

## Result

The purchase eventually completed with a total of zero coins, and the application returned the challenge flag.

![The store response confirms that the flag item was purchased for zero coins and displays the flag.](/assets/writeups/n0v4ctf-2026/can-you-buy-flag-purchase-result.png)

The N0v4CTF checker accepted the flag and awarded 100 points.

![The challenge checker confirms a correct submission worth 100 points.](/assets/writeups/n0v4ctf-2026/can-you-buy-flag-accepted.png)
