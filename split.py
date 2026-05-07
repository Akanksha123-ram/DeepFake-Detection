import os
import shutil
import random

# 🔹 Source folders (downloaded wale)
real_src = "real"
fake_src = "fake"

# 🔹 Target dataset folder
base_dir = "dataset"

# Folder structure create
splits = ["train", "valid", "test"]
classes = ["real", "fake"]

for split in splits:
    for cls in classes:
        os.makedirs(os.path.join(base_dir, split, cls), exist_ok=True)

# Function to split data
def split_data(source, train=0.7, valid=0.15, test=0.15):
    files = os.listdir(source)
    random.shuffle(files)

    total = len(files)
    train_end = int(total * train)
    valid_end = train_end + int(total * valid)

    return (
        files[:train_end],
        files[train_end:valid_end],
        files[valid_end:]
    )

# Split real images
real_train, real_valid, real_test = split_data(real_src)

# Split fake images
fake_train, fake_valid, fake_test = split_data(fake_src)

# Copy function
def copy_files(file_list, source, dest):
    for file in file_list:
        shutil.copy(os.path.join(source, file), os.path.join(dest, file))

# Copy REAL
copy_files(real_train, real_src, os.path.join(base_dir, "train/real"))
copy_files(real_valid, real_src, os.path.join(base_dir, "valid/real"))
copy_files(real_test, real_src, os.path.join(base_dir, "test/real"))

# Copy FAKE
copy_files(fake_train, fake_src, os.path.join(base_dir, "train/fake"))
copy_files(fake_valid, fake_src, os.path.join(base_dir, "valid/fake"))
copy_files(fake_test, fake_src, os.path.join(base_dir, "test/fake"))

print("✅ Dataset split complete!")