"""
Download Human Phenotype Ontology (HPO) data
"""
import requests
from pathlib import Path
from tqdm import tqdm

class HPODownloader:
    def __init__(self, output_dir="data/raw/hpo"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        self.urls = {
            'hp.obo': 'http://purl.obolibrary.org/obo/hp.obo',
            'phenotype.hpoa': 'http://purl.obolibrary.org/obo/hp/hpoa/phenotype.hpoa',
            'genes_to_phenotype.txt': 'http://purl.obolibrary.org/obo/hp/hpoa/genes_to_phenotype.txt',
            'phenotype_to_genes.txt': 'http://purl.obolibrary.org/obo/hp/hpoa/phenotype_to_genes.txt',
        }
    
    def download_file(self, url, filename):
        """Download a single file"""
        print(f"Downloading {filename}...")
        try:
            response = requests.get(url, stream=True)
            response.raise_for_status()
            
            filepath = self.output_dir / filename
            total_size = int(response.headers.get('content-length', 0))
            
            with open(filepath, 'wb') as f, tqdm(
                total=total_size,
                unit='B',
                unit_scale=True,
                desc=filename
            ) as pbar:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
                    pbar.update(len(chunk))
            
            print(f"✅ Downloaded: {filepath}")
            return filepath
            
        except Exception as e:
            print(f"❌ Error downloading {filename}: {e}")
            return None
    
    def download_all(self):
        """Download all HPO files"""
        print("=" * 60)
        print("DOWNLOADING HPO DATABASE")
        print("=" * 60)
        
        downloaded = {}
        for filename, url in self.urls.items():
            filepath = self.download_file(url, filename)
            if filepath:
                downloaded[filename] = filepath
        
        print(f"\n✅ Downloaded {len(downloaded)}/{len(self.urls)} files")
        return downloaded

def main():
    downloader = HPODownloader()
    downloader.download_all()
    
    print("\n" + "=" * 60)
    print("HPO DOWNLOAD COMPLETE!")
    print("=" * 60)

if __name__ == "__main__":
    main()