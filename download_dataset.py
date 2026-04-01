import kagglehub
import os
import shutil

# Download latest version
print("Downloading TMDB Movie Metadata dataset...")
path = kagglehub.dataset_download("tmdb/tmdb-movie-metadata")

print("Path to dataset files:", path)

# List downloaded files
print("\nFiles in dataset:")
for file in os.listdir(path):
    print(f"  - {file}")
    file_path = os.path.join(path, file)
    file_size = os.path.getsize(file_path) / (1024 * 1024)  # Convert to MB
    print(f"    Size: {file_size:.2f} MB")

# Copy files to current directory for easier access
current_dir = os.path.dirname(os.path.abspath(__file__))
data_dir = os.path.join(current_dir, 'data')

# Create data directory if it doesn't exist
os.makedirs(data_dir, exist_ok=True)

print(f"\nCopying files to {data_dir}...")
for file in os.listdir(path):
    if file.endswith('.csv'):
        src = os.path.join(path, file)
        dst = os.path.join(data_dir, file)
        shutil.copy2(src, dst)
        print(f"  Copied: {file}")

print("\nDataset download complete!")
print(f"CSV files are available in: {data_dir}")
