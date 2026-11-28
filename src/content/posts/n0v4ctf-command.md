---
title: "Command — OS Command Injection in a User Lookup"
published: 2026-11-29
description: "A user search passed untrusted input into a shell command."
category: N0v4CTF 2026
tags: [Web Security, N0v4CTF 2026, Command Injection]
image: "/assets/writeups/n0v4ctf-2026/command-brief.png"
lang: en
---

## Challenge

Command was a N0v4CTF 2026 web challenge built around a simple user search. The page accepted a search term and returned a server-generated result.

![Command challenge briefing showing the user search prompt.](/assets/writeups/n0v4ctf-2026/command-brief.png)

## Findings

A regular search returned a short directory record in the Query Output panel.

![The directory returns the admin account record in its query output.](/assets/writeups/n0v4ctf-2026/command-lookup-result.png)

The server treated part of the search input as shell syntax. The response included operating system command output alongside the lookup result, which confirmed that the behavior went beyond a search error. Any files readable by the web process were within the potential impact of that mistake.

![Burp Suite shows the challenge process account in the response HTML.](/assets/writeups/n0v4ctf-2026/command-burp-process-response.png)

## Defensive Takeaways

Implement user search with an application or database API. If a separate process is required, invoke a fixed executable with separate arguments and keep the shell out of the call. Run the web process with only the file permissions it needs.

## Result

The HTTP response contained the flag in its HTML.

![Burp Suite shows the flag in the HTTP response.](/assets/writeups/n0v4ctf-2026/command-burp-flag-response.png)

The rendered response shows where the flag appeared on the directory page.

![Burp Suite's response preview shows the directory page displaying the flag.](/assets/writeups/n0v4ctf-2026/command-flag-output.png)

The flag recovered from the challenge was accepted by the N0v4CTF checker for 100 points.

![The challenge checker confirms a correct submission worth 100 points.](/assets/writeups/n0v4ctf-2026/command-accepted.png)
