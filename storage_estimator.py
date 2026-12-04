
# Storage Estimator

print("STORAGE ESTIMATOR")

number_of_files = int(input("Enter the number of files: "))
size_per_file = float(input("Enter the average size of each file (MB): "))

total_storage = number_of_files * size_per_file

total_storage_gb = total_storage / 1024

print(f"Estimated total storage required: {total_storage:.2f} MB")
print(f"Estimated total storage required: {total_storage_gb:.4f} GB")