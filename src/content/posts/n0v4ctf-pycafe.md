---
title: "PyCafe — Template Injection in a Menu Preview"
published: 2026-11-29
description: "The menu preview treated a custom drink name as source code in a Jinja template."
category: N0v4CTF 2026
tags: [Web Security, N0v4CTF 2026, SSTI, Input Validation]
image: "/assets/writeups/n0v4ctf-2026/pycafe-brief.png"
lang: en
---

## Challenge

PyCafe was a N0v4CTF 2026 web challenge that let customers preview a custom drink name on a coffee shop menu. The feature looked like a small text substitution.

![PyCafe challenge briefing introducing the custom drink preview.](/assets/writeups/n0v4ctf-2026/pycafe-brief.png)

## Findings

The menu form had a single text field for naming the featured drink.

![The PyCafe menu form before submitting a custom drink name.](/assets/writeups/n0v4ctf-2026/pycafe-menu-form.png)

The preview showed the evaluated result of a simple expression submitted as the name. This established that the Jinja renderer treated the value as template source. The input filter rejected some values, while the underlying renderer could still evaluate user-controlled expressions. The accepted solve confirmed that the preview could disclose local file contents.

## Defensive Takeaways

Use a fixed menu template with the drink name supplied as a string. Validate the name for the product's needs, such as length, and use HTML escaping when rendering it. A useful regression check is to submit template-like text and confirm that it appears literally in the preview.

## Result

The flag appeared as the featured item on the menu preview.

![The PyCafe menu preview displays the flag on the daily board.](/assets/writeups/n0v4ctf-2026/pycafe-flag-output.png)

The N0v4CTF checker accepted the flag and awarded 100 points.

![The challenge checker confirms a correct submission worth 100 points.](/assets/writeups/n0v4ctf-2026/pycafe-accepted.png)
