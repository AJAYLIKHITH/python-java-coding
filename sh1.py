import shutil

# Example: Copy a file
shutil.copy("source.txt", "destination.txt")

# Example: Get disk usage statistics
usage = shutil.disk_usage("/")
print(f"Total: {usage.total}, Used: {usage.used}, Free: {usage.free}")
