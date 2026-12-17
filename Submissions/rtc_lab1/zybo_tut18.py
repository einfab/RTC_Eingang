# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021

@author: Net
$list 130
$comment RegBlock example with dma bridge - reading profiler time stamps
"""
import time

from regBlockEMU import RegBlock

ip_dict = {'bridge': 0x43C00000, 'core': 0x83C10000}

ip = dict()

for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))

print(ip)

ip['bridge'].set_u32(0x1,0x12345678)

# get profiler register value, timetick in multiples of clk cycles = 10ns
reg_addr = 0x200


timestamps = []
for i in range(10):
    timestamps.append(ip['bridge'].get_u32(reg_addr))
    time.sleep(0.1)
# sleep time is 100ms --> explain the actual measured timestamps!!!

print(timestamps)

# convert timestamps to ms
# timestamp is given in 10ns steps
print('List of timestamps from profiler register 0x200 in IP-core "dma_axi_bridge":')
for item in timestamps:
    print('{} ms'.format(item/100000))


#=============================================================================================
#
#  TODO:  determine the min, max and average delta times of the for-loop iterations in usec

# the values are already the time between two reads
# first value is not from the loop, so we skip it
delta_us = []
for item in timestamps[1:]:
    delta_us.append(item/100)  # 10ns -> us
print('\ndelta times in us:',delta_us)
print('min:',min(delta_us),'us')
print('max:',max(delta_us),'us')
print('average:',sum(delta_us)/len(delta_us),'us')

while True:
    time.sleep(1)
