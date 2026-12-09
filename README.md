# Victim Cache Implementation in gem5

School: Lehigh University  
Course: ECE 401 Advanced Computer Architecture | Fall 2026  
Student Name: Gutian Luo  

## 1. Overview

This project implements Jouppi's 1990 victim cache using gem5 26.0.0.0: a small buffer that holds only evicted blocks, aimed at reducing conflict misses that direct-mapped caches suffer from.

Upstream: https://github.com/gem5/gem5

Modified source files:

- `src/mem/cache/Cache.py`
- `src/mem/cache/base.hh`
- `src/mem/cache/base.cc`
- `src/mem/cache/cache.cc`

## 2. Installation

Tested on Ubuntu 24.04 (WSL2).

Run the following commands from the project repository root.
```bash
sudo apt update
sudo apt install -y build-essential git m4 scons python3-dev \
    zlib1g-dev libprotobuf-dev protobuf-compiler libprotoc-dev \
    libgoogle-perftools-dev binutils-riscv64-linux-gnu

scons build/RISCV/gem5.opt -j6
```

## 3. Configuration

Configuration files in:

- `configs/learning_gem5/part1/baseline-riscv.py`
- `configs/learning_gem5/part1/victim-riscv.py`

| Component | Configuration |
| --- | --- |
| CPU | RiscvTimingSimpleCPU, 1 GHz |
| Simulation Mode | Syscall Emulation (SE) |
| Cache Line SIze | 16 B |
| L1I | 4 KiB, direct-mapped |
| L1D | 4/8/16 KiB, direct-mapped |
| Victim Cache | 0/1/2/4 entries, fully associative, LRU |
| L2 | 1 MiB, direct-mapped |
| Memory | 512 MiB, DDR3-1600 |

A victim cache size of 0 entries represents the baseline configuration (no VC).

## 4. Experiments

Six assembly test programs in: `experiments/src/`.
The corresponding compiled executables in: `experiments/bin/`.

To rebuild the executables:
```bash
for name in nonconflict conflict2 conflict3 conflict5 mixed dirty; do
    riscv64-linux-gnu-as -march=rv64i -mabi=lp64 \
        experiments/src/$name.s -o experiments/bin/$name.o &&
    riscv64-linux-gnu-ld --no-relax \
        experiments/bin/$name.o -o experiments/bin/$name.elf
done
rm experiments/bin/*.o
```

To run all experiments:
```bash
bash experiments/run.sh
```

## 5. Results

All 30 experiments across six test programs completed successfully.

Original gem5 outputs in: `experiments/results/matrix/`.

To regenerate the summary:
```bash
python3 experiments/analyze.py
```

Output: `experiments/results/summary.csv`

## Reference
N. P. Jouppi, "Improving Direct-Mapped Cache Performance by the Addition of a Small Fully-Associative Cache and Prefetch Buffers," ISCA, 1990.