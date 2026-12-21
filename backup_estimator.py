def ask_positive(message):
    while True:
        try:
            value = float(input(message))
            if value > 0:
                return value
            print("Value must be greater than 0.")
        except ValueError:
            print("Please enter a number.")

count = int(ask_positive("Number of files: "))
total_mb = 0
for i in range(count):
    total_mb = total_mb + ask_positive("File size in MB: ")

copies = int(ask_positive("Number of backup copies: "))
total_mb = total_mb * copies

storage_mb = ask_positive("Available storage in GB: ") * 1024
speed = ask_positive("Speed in Mbps: ")

print("Total size in MB:", total_mb)
if total_mb <= storage_mb:
    print("The backup fits.")
else:
    print("The backup does not fit.")
print("Time in seconds:", total_mb * 8 / speed)