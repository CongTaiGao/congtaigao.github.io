---
title: "PHP RCE — Unsafe URL Fetching and File Inclusion"
published: 2026-11-29
description: "A remote resource fetcher could reach an internal PHP component that performed unsafe file inclusion."
category: N0v4CTF 2026
tags: [Web Security, N0v4CTF 2026, SSRF, File Inclusion]
image: "/assets/writeups/n0v4ctf-2026/php-rce-brief.png"
lang: en
---

## Challenge

PHP RCE was a N0v4CTF 2026 web challenge about an image diagnostics tool. The public form took a remote resource URL and displayed a policy that was supposed to block access to private and loopback addresses.

![The Webfetch Image Diagnostic Tool with its default example URL and network policy notice.](/assets/writeups/n0v4ctf-2026/php-rce-brief.png)

## Findings

The fetcher's destination check could disagree with the destination actually used for the connection. The application was able to reach an internal PHP component that performed file inclusion based on input. The solve confirmed code execution and access to the challenge flag.

The impact came from the combination of the two issues. Restricting access to the PHP component to the local network was insufficient when another part of the service could send requests on the user's behalf.

## Defensive Takeaways

Validate the destination address used for the actual connection and recheck it after redirects. Apply outbound network restrictions so the fetcher cannot reach internal services. Use fixed file references in PHP instead of allowing request data to select files for inclusion.

## Result

The N0v4CTF checker accepted the flag and awarded 100 points.

![The challenge checker confirms a correct submission worth 100 points.](/assets/writeups/n0v4ctf-2026/php-rce-accepted.png)
