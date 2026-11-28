---
title: "NovaMart!!! — Race Condition in Coupon Redemption"
published: 2026-11-29
description: "A coupon limited to one use could change the same cart more than once under concurrent requests."
category: N0v4CTF 2026
tags: [Web Security, N0v4CTF 2026, Race Condition, Business Logic]
image: "/assets/writeups/n0v4ctf-2026/novamart-brief.png"
lang: en
---

## Challenge

NovaMart!!! was a N0v4CTF 2026 web challenge about a store that credited each account with $9,900. The target product remained $1 above that balance after a single discount, so the coupon's one-use rule mattered.

![NovaMart challenge briefing describing the starting wallet balance and one-use coupon.](/assets/writeups/n0v4ctf-2026/novamart-brief.png)

## Findings

Ordinary use matched the advertised rule. The first redemption changed the price, and the store rejected a second sequential attempt.

![The NovaMart cart shows a 9,901-dollar total and a message that the coupon has already been used.](/assets/writeups/n0v4ctf-2026/novamart-cart-result.png)

Under concurrent activity, the same cart received more than one discount and the purchase went through.

That difference is consistent with a gap between checking whether a coupon was available and recording its redemption. Multiple requests could act on the same cart state before the store recorded the coupon as used.

## Defensive Takeaways

Perform the eligibility check, redemption, and cart update in one atomic transaction. Enforce the one-use rule with a database constraint scoped to the account or cart. When testing the fix, assert that the final cart contains one discount under concurrent requests.

## Result

Checkout returned the flag after the cart price fell below the wallet balance.

![Terminal output shows multiple discounts and a successful checkout response containing the flag.](/assets/writeups/n0v4ctf-2026/novamart-checkout-result.png)

The N0v4CTF checker awarded 100 points for the submission.

![The challenge checker confirms a correct submission worth 100 points.](/assets/writeups/n0v4ctf-2026/novamart-accepted.png)
