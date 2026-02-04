
# Performance Analysis of Distributed Workloads over Heterogeneous Nodes

## Overview
This project evaluates how heterogeneous compute nodes affect performance in a distributed system.
A master node distributes CPU-bound tasks to multiple worker nodes using TCP sockets and measures
latency, throughput, and load imbalance.

## Architecture
- master.py: Central scheduler and collector
- worker.py: Executes tasks and reports performance
- workload.py: Synthetic CPU workload
- analysis.py: Result analysis

## How to Run
1. Start workers:
   python worker.py --port 5001
   python worker.py --port 5002

2. Start master:
   python master.py --workers localhost:5001 localhost:5002

## Metrics
- Task completion time
- Per-node execution time
- Load imbalance

## Requirements
Python 3.x (Linux recommended)
