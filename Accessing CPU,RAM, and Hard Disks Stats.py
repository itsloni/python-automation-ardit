# Here is showing how to access statistics on cpu, ram and hard-disks
#To access this we need teh psutil library which is s a third party library
import psutil
# Note we're doing print here only because we want to see the outcome in the terminal
# We start by accessing the processes
# so for cpu we do:
print(psutil.cpu_count()) # This gives the cores of your cpu
print(psutil.cpu_count(logical=False)) # This gives the number of ONLY the physical cores

# If you want to know the current cpu core percentage you do:
print(psutil.cpu_percent(interval=1))# The higher the interval number the more accurate it is

# if you want to get the series of values that shows the time in seconds that the cpu spends ina  given mode you do:
# Now theser are written in tuples so a good way to extract the value of one of the stats is by just writing the name of the stat after the method as shown in line 17
print(psutil.cpu_times())
print(psutil.cpu_stats()) # This gives a more detailed info on the cpu usage
print(psutil.cpu_times().system)# system is a stat inside the tuple

# To check the frequency of the cpu we simply do :
print(psutil.cpu_freq()) # it gives you th current frequency in megahertz and then also the min. and max. aswell.

# NOW FOR TEH ROM
#This is the temporary  memory of your system, and you can access it by:
print(psutil.virtual_memory()) # it gives you in bytes and gives you the available, the percent used and like the free space etc.

#Now if you want to see teh swap memory/ swap space which is the memory that the system uses when it's full which is located on the hard disk you use:
print(psutil.swap_memory()) # And you get the result

#Now for your HARD DISKS, if you want tto know the current state you do:

print(psutil.disk_usage("/"))

# You can also get the partitions of your hard disk if it is partitioned and you want to know:
print(psutil.disk_partitions()) # you get the output as a list

