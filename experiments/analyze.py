from pathlib import Path
import csv

results = Path("experiments/results")

with open(results / "summary.csv", "w") as f:
    w = csv.writer(f)
    w.writerow(["Test Program", "L1D Size (KiB)", "VC Entries",
                "Simulation Time (Ticks)", "CPI",
                "L1D Misses", "VC Hits", "Effective Misses"
    ])

    for result in sorted(results.glob("matrix/*/stats.txt")):
        program, size, entries = result.parent.name.split("-")
        stats = {}

        for line in result.read_text().splitlines():
            if len(line.split()) >= 2:
                stats[line.split()[0]] = line.split()[1]

        w.writerow([
            program, size, entries,
            stats["simTicks"], stats["system.cpu.cpi"],
            stats["system.cpu.dcache.demandMisses::total"],
            stats.get("system.victim.demandHits::total", 0),
            stats["system.l2cache.demandAccesses::cpu.data"]
        ])
