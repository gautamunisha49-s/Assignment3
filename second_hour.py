# Ask for a number of seconds and convert it into hours, minutes and seconds using // and %. (1 hour
# = 3600 seconds, 1 minute = 60 seconds.)

second = float(input("Enter number of second:"))

hour = second // 3600
remaining_second = second % 3600                   #second % 3600 yo chaii remaining second nikalna laii gareko kinaki 1hr paxi ta 120 second hatera aaunu paro ni ta so
minutes = remaining_second //  60                              
second_1 = remaining_second % 60

print("Time is:", hour, "Hour", minutes, "minutes", second_1, "second.") 

