# Copyright (c) 2015 Jason Power
# All rights reserved.
#
# Redistribution and use in source and binary forms, with or without
# modification, are permitted provided that the following conditions are
# met: redistributions of source code must retain the above copyright
# notice, this list of conditions and the following disclaimer;
# redistributions in binary form must reproduce the above copyright
# notice, this list of conditions and the following disclaimer in the
# documentation and/or other materials provided with the distribution;
# neither the name of the copyright holders nor the names of its
# contributors may be used to endorse or promote products derived from
# this software without specific prior written permission.
#
# THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
# "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
# LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR
# A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT
# OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
# SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT
# LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE,
# DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY
# THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
# (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
# OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

"""
This is the RISCV equivalent to `simple.py` (which is designed to run using the
X86 ISA). More detailed documentation can be found in `simple.py`.
"""

import argparse # Parse command line arguments.
import sys # Return simulation exit code.
from pathlib import Path # Handle file paths.

import os
import m5
from m5.objects import *
from caches import L1ICache, L1DCache, L2Cache

# Parse command line arguments.
parser = argparse.ArgumentParser()
parser.add_argument("--vc-entries", type=int, default=0)
parser.add_argument("--l1d-size", type=int, default=4)
parser.add_argument("--bin", type=Path)
args = parser.parse_args()

system = System()

system.clk_domain = SrcClockDomain()
system.clk_domain.clock = "1GHz"
system.clk_domain.voltage_domain = VoltageDomain()

system.mem_mode = "timing"
system.mem_ranges = [AddrRange("512MiB")]
system.cache_line_size = 16
system.cpu = RiscvTimingSimpleCPU()

system.membus = SystemXBar()

# L1 caches
system.cpu.icache = L1ICache()
system.cpu.dcache = L1DCache()

system.cpu.icache.size = "4KiB"
system.cpu.icache.assoc = 1

system.cpu.dcache.size = str(args.l1d_size) + "KiB" # Make L1D size configurable.
system.cpu.dcache.assoc = 1

system.cpu.icache.connectCPU(system.cpu)
system.cpu.dcache.connectCPU(system.cpu)

# L1-to-L2 bus
system.l2bus = L2XBar()
system.cpu.icache.connectBus(system.l2bus)

# Insert victim cache between L1D and L2.
if args.vc_entries:
    system.victim = Cache(
        size=str(16 * args.vc_entries) + "B",
        assoc=args.vc_entries,
        clusivity="mostly_excl",
        victim_only=True,
        tag_latency=1,
        data_latency=1,
        response_latency=1,
        mshrs=4,
        tgts_per_mshr=20,
    )
    system.cpu.dcache.writeback_clean = True
    system.cpu.dcache.mem_side = system.victim.cpu_side
    system.victim.mem_side = system.l2bus.cpu_side_ports
else:
    system.cpu.dcache.connectBus(system.l2bus)

# L2 cache
system.l2cache = L2Cache()
system.l2cache.size = "1MiB"
system.l2cache.assoc = 1

system.l2cache.connectCPUSideBus(system.l2bus)
system.l2cache.connectMemSideBus(system.membus)

system.cpu.createInterruptController()

system.mem_ctrl = MemCtrl()
system.mem_ctrl.dram = DDR3_1600_8x8()
system.mem_ctrl.dram.range = system.mem_ranges[0]
system.mem_ctrl.port = system.membus.mem_side_ports

system.system_port = system.membus.cpu_side_ports

thispath = os.path.dirname(os.path.realpath(__file__))
if args.bin: # Select the binary for simulation.
    binary = str(args.bin.resolve())
else:
    binary = os.path.join(
        thispath,
        "../../../",
        "tests/test-progs/hello/bin/riscv/linux/hello",
    )

system.workload = SEWorkload.init_compatible(binary)

process = Process()
process.cmd = [binary]
system.cpu.workload = process
system.cpu.createThreads()

root = Root(full_system=False, system=system)
m5.instantiate()

print(f"Beginning simulation!")
exit_event = m5.simulate()
print(f"Exiting @ tick {m5.curTick()} because {exit_event.getCause()}")

sys.exit(exit_event.getCode()) # Return simulation exit code.
