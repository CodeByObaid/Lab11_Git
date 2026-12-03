
# ---- INPUT ----
student_name = input("Enter your name: ")
file_count = int(input("Enter number of files: "))                
average_size_mb = float(input("Enter average file size in MB: "))  
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))
number_of_backup_copies = int(input("Enter number of backup copies: "))

# ---- PROCESSING ----
total_mb = file_count * average_size_mb
total_gb = total_mb / 1024
total_megabits = total_mb * 8          
transfer_seconds = total_megabits / upload_speed_mbps
transfer_minutes = transfer_seconds / 60
transfer_hours = transfer_minutes / 60

# Optional challenge: original files + backup copies
total_copies = 1 + number_of_backup_copies
backup_total_mb = total_mb * total_copies
backup_total_gb = backup_total_mb / 1024

# ---- OUTPUT ----
print("Student:", student_name)
print("Total storage (MB):", total_mb)
print("Approx. total storage (GB):", total_gb)
print("Ideal transfer time (seconds):", transfer_seconds)
print("Ideal transfer time (minutes):", transfer_minutes)
print("Ideal transfer time (hours):", transfer_hours)
print("Storage including backups (MB):", backup_total_mb)
print("Storage including backups (GB):", backup_total_gb)
print("Storage estimation completed successfully.")