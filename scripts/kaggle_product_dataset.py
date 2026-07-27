import kagglehub

# Download latest version
path = kagglehub.dataset_download("kartikeybartwal/product-price-estimation-dataset")

print("Path to dataset files:", path)
