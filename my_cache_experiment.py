# configs/my_cache_experiment.py
from m5.objects import *

system = System()
system.clk_domain = SrcClockDomain(clock="2GHz", voltage_domain=VoltageDomain())
system.mem_mode = "timing"
system.mem_ranges = [AddrRange("512MB")]

system.cpu = TimingSimpleCPU()

# L1 and L2 caches
system.l1i = L1ICache(size="64kB", assoc=4)
system.l1d = L1DCache(size="64kB", assoc=4)
system.l2 = L2Cache(size="512kB", assoc=16)
system.l2bus = L2XBar()

# Memory controller
system.membus = SystemXBar()
system.mem_ctrl = DDR3_1600_8x8(range=system.mem_ranges[0])
system.mem_ctrl.port = system.membus.master

# CPU connections
system.cpu.icache_port = system.l1i.cpu_side
system.cpu.dcache_port = system.l1d.cpu_side
system.l1i.mem_side = system.l2bus.slave
system.l1d.mem_side = system.l2bus.slave
system.l2.cpu_side = system.l2bus.master
system.l2.mem_side = system.membus.slave
system.system_port = system.membus.slave

root = Root(full_system=False, system=system)

