
# Storage Estimator
# Estimates total storage required in megabytes

print("STORAGE ESTIMATOR")

number_of_files = int(input("Enter the number of files: "))
size_per_file = float(input("Enter the average size of each file (MB): "))

total_storage = number_of_files * size_per_file

print(f"Estimated total storage required: {total_storage:.2f} MB")