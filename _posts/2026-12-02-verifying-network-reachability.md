---
layout: post
title: "Verifying reachability across cloud and Kubernetes"
description: "A model-based approach to reasoning about network policy across AWS VPC and Kubernetes."
date: 2026-12-02 00:00:00 +0330
category: "Network Engineering"
tags: ["AWS", "Kubernetes", "NetworkPolicy", "Formal verification"]
excerpt: "Why a single network policy is not enough to reason about end-to-end reachability, and how netproof approaches that problem."
toc: true
---

Network access is an end-to-end property. A workload can be protected by one policy layer while another layer changes the possible paths to it. This is especially important when cloud networking and Kubernetes are managed independently.

## The question

Can a source reach a destination under a given set of routes and policies? A useful answer must describe the assumptions, protocol and destination, and distinguish a positive reachability result from a missing or incomplete model.

## Why model multiple layers?

An AWS VPC may include route tables, security groups, network ACLs, gateways and peering. Kubernetes adds workload identity and network policy. Looking at just one layer can miss interactions across the boundary. Runtime behavior also depends on the deployed implementation and configuration.

## The netproof approach

[netproof](https://github.com/AboalfazlForooghi2004/netproof) is a read-only project that models selected AWS VPC and Kubernetes NetworkPolicy constructs together and uses Z3 to reason about reachability. Its repository documents the supported configuration inputs and commands, including Terraform JSON import.

The useful distinction is between finding a possible path and proving that no path exists within the model. A solver result applies only to the modeled semantics and supplied data. It does not by itself prove what every production packet will do.

## How to validate a finding

- Establish the scope, input configuration version and supported constructs.
- Inspect route selection, isolation boundaries and policy assumptions.
- Compare a model result with an authorized, controlled lab or runtime observation.
- Document unknowns and unsupported behavior instead of treating them as proof of isolation.

## Scope and limitations

This note describes an engineering approach and the linked project's documented intent. It is not a report of production deployment, a security certification, or an empirical benchmark. The original repository is the source for implementation details and current limitations.

## Further reading

- [netproof source and documentation](https://github.com/AboalfazlForooghi2004/netproof)
- [Kubernetes Network Policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/)
- [Z3 theorem prover](https://github.com/Z3Prover/z3)
