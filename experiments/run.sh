#!/bin/bash
set -e

run() {
    ./build/RISCV/gem5.opt \
        -d experiments/results/matrix/$1-$2-$3 \
        configs/learning_gem5/part1/victim-riscv.py \
        --bin=experiments/bin/$1.elf \
        --l1d-size=$2 \
        --vc-entries=$3
}

# Conflict and capacity test
for test in nonconflict conflict2 conflict3 conflict5; do
    for entries in 0 1 2 4; do
        run $test 4 $entries
    done
done

# Mixed conflict test
for size in 4 8 16; do
    for entries in 0 1 2 4; do
        run mixed $size $entries
    done
done

# Dirty block correctness test
for entries in 0 1; do
    run dirty 4 $entries
done