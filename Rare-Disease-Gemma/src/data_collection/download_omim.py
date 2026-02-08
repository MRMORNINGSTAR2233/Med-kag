"""
Download OMIM data (requires API key)
Note: For competition, we'll use publicly available OMIM titles
"""
import requests
from pathlib import Path
import pandas as pd

class OMIMDownloader:
    def __init__(self, output_dir="data/raw/omim"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    def download_mim_titles(self):
        """
        Download OMIM titles (publicly available)
        Note: Full OMIM access requires registration at omim.org
        For this competition, we use the public mim2gene file
        """
        print("=" * 60)
        print("DOWNLOADING OMIM DATA")
        print("=" * 60)
        
        print("\nNote: Full OMIM data requires registration at https://omim.org/downloads")
        print("For this demo, we'll use publicly available gene-disease mappings")
        
        # Public OMIM gene map
        url = "https://omim.org/static/omim/data/mim2gene.txt"
        
        try:
            print("Downloading mim2gene.txt...")
            response = requests.get(url)
            
            if response.status_code == 200:
                filepath = self.output_dir / "mim2gene.txt"
                with open(filepath, 'w') as f:
                    f.write(response.text)
                print(f"✅ Downloaded: {filepath}")
            else:
                print(f"❌ Status code: {response.status_code}")
                print("You may need to download manually from https://omim.org/downloads")
                
        except Exception as e:
            print(f"❌ Error: {e}")
            print("\nManual download instructions:")
            print("1. Go to https://omim.org/downloads")
            print("2. Register for free access")
            print("3. Download mim2gene.txt")
            print(f"4. Save to {self.output_dir}/mim2gene.txt")

def main():
    downloader = OMIMDownloader()
    downloader.download_mim_titles()
    
    print("\n" + "=" * 60)
    print("OMIM DOWNLOAD COMPLETE!")
    print("=" * 60)

if __name__ == "__main__":
    main()