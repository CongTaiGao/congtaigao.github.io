---
title: "Online Greeting Cards — Server-Side Template Injection"
published: 2026-11-29
description: "The greeting card preview evaluated user input as template code despite its keyword filter."
category: N0v4CTF 2026
tags: [Web Security, N0v4CTF 2026, SSTI, Input Validation]
image: "/assets/writeups/n0v4ctf-2026/online-greeting-cards-brief.png"
lang: en
---

## Challenge

Online Greeting Cards was a N0v4CTF 2026 web challenge with a form for previewing a personalized card. The challenge description highlighted a keyword filter in the preview workflow.

![The greeting card form with fields for the recipient and message.](/assets/writeups/n0v4ctf-2026/online-greeting-cards-brief.png)

## Findings

A preview returned the value of an expression entered in the form. That observation showed that the server evaluated part of the input as template code. The keyword filter blocked some input, while the template engine still had access to capabilities beyond formatting text. The solve confirmed that the preview could expose a file readable by the application.

![The Send a Wish form filled in before generating the card, with the message field obscured.](/assets/writeups/n0v4ctf-2026/online-greeting-cards-preview-form.png)

## Defensive Takeaways

Render a fixed Jinja template and pass the recipient and message as data. Enable escaping for HTML output and use a narrow template context. Keep sensitive files outside the renderer's permissions, especially when a product supports user-authored templates.

## Result

The generated card displayed the flag in the greeting message.

![The generated greeting card shows the flag in its message.](/assets/writeups/n0v4ctf-2026/online-greeting-cards-flag-output.png)

The N0v4CTF checker accepted the flag and awarded 100 points.

![The challenge checker confirms a correct submission worth 100 points.](/assets/writeups/n0v4ctf-2026/online-greeting-cards-accepted.png)
