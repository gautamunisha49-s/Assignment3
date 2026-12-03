#Ask for the pack size and the daily use, both in MB. Print how many full days the pack lasts, the data left on the last day, and the pack size in GB(1 GB= 1024 MB).

data_pack = int(input("Enter data pack:"))
daily_use = float(input("Enter Daily use:"))

pack_lasts = int(input("How many days lasts pack:"))

last_day_data = data_pack - pack_lasts

pack_size = data_pack/1024
print("pack size in gb:", pack_size)
print("pack size in gb in 2 decimal:", round(pack_size, 2))


# 1 gb = 1024 mb 
# 1 mb = 1/1024 gb