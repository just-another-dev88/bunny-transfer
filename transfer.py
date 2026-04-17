import requests
import os
import sys

class BunnyStorage:
    def __init__(self, zone_name, access_key, region='de'):
        self.zone_name = zone_name
        self.access_key = access_key
        self.region = region
        self.base_url = f"https://{region}.storage.bunnycdn.com/{zone_name}/"
        if region == 'de' or not region:
            self.base_url = f"https://storage.bunnycdn.com/{zone_name}/"
        
        self.headers = {
            "AccessKey": self.access_key,
        }

    def list_files(self, path=""):
        if path and not path.endswith('/'):
            path += '/'
        
        url = self.base_url + path
        headers = {**self.headers, "accept": "application/json"}
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return response.json()

    def download_stream(self, path):
        url = self.base_url + path
        return requests.get(url, headers=self.headers, stream=True)

    def upload_stream(self, path, data):
        url = self.base_url + path
        # Note: Bunny.net API expects application/octet-stream for file uploads
        headers = {**self.headers, "Content-Type": "application/octet-stream"}
        response = requests.put(url, data=data, headers=headers)
        response.raise_for_status()
        return response

def transfer_recursive(source_storage, dest_storage, current_path=""):
    print(f"Listing files in: {current_path or '/'}")
    items = source_storage.list_files(current_path)
    
    for item in items:
        item_name = item['ObjectName']
        full_path = f"{current_path}{item_name}"
        
        if item['IsDirectory']:
            # Recursively transfer directory
            transfer_recursive(source_storage, dest_storage, f"{full_path}/")
        else:
            print(f"Transferring: {full_path} ...")
            try:
                with source_storage.download_stream(full_path) as r:
                    r.raise_for_status()
                    # Use iter_content for reliable streaming
                    dest_storage.upload_stream(full_path, r.iter_content(chunk_size=1024*1024))
                print(f"Successfully transferred: {full_path}")
            except Exception as e:
                print(f"Failed to transfer {full_path}: {e}")

if __name__ == "__main__":
    # Example usage or CLI arguments
    # For security, use environment variables
    SRC_ZONE = os.environ.get("BUNNY_SRC_ZONE")
    SRC_KEY = os.environ.get("BUNNY_SRC_KEY")
    SRC_REGION = os.environ.get("BUNNY_SRC_REGION", "de")
    
    DST_ZONE = os.environ.get("BUNNY_DST_ZONE")
    DST_KEY = os.environ.get("BUNNY_DST_KEY")
    DST_REGION = os.environ.get("BUNNY_DST_REGION", "de")
    
    if not all([SRC_ZONE, SRC_KEY, DST_ZONE, DST_KEY]):
        print("Error: Missing environment variables.")
        print("Please set: BUNNY_SRC_ZONE, BUNNY_SRC_KEY, BUNNY_DST_ZONE, BUNNY_DST_KEY")
        sys.exit(1)
        
    source = BunnyStorage(SRC_ZONE, SRC_KEY, SRC_REGION)
    dest = BunnyStorage(DST_ZONE, DST_KEY, DST_REGION)
    
    try:
        transfer_recursive(source, dest)
        print("\nTransfer completed successfully!")
    except Exception as e:
        print(f"\nAn error occurred during transfer: {e}")
        sys.exit(1)
