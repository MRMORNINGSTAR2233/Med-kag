"""
Master script to download all datasets (UPDATED)
"""
import sys
from pathlib import Path

# Add src to path
sys.path.append(str(Path(__file__).parent.parent))

from data_collection.download_orphanet import OrphanetDownloader
from data_collection.download_hpo import HPODownloader
from data_collection.download_omim import OMIMDownloader

def main():
    print("=" * 80)
    print(" " * 20 + "RARE DISEASE DATA COLLECTION")
    print("=" * 80)
    print("\nThis will download:")
    print("1. Orphanet Database (~500MB)")
    print("   - Disease inventory (ESSENTIAL)")
    print("   - Phenotype associations (ESSENTIAL)")
    print("   - Gene associations (optional)")
    print("   - Epidemiology data (optional)")
    print("2. Human Phenotype Ontology (~50MB)")
    print("3. OMIM Gene Mappings (~5MB)")
    print("\nEstimated time: 5-10 minutes")
    print("\nNOTE: Some optional files may not be available - this is OK!")
    print("=" * 80)
    
    input("\nPress Enter to continue...")
    
    # Download Orphanet
    print("\n\n📥 STEP 1/3: ORPHANET")
    orphanet = OrphanetDownloader()
    orphanet.download_all()
    
    diseases_df = orphanet.parse_diseases()
    phenotypes_df = orphanet.parse_phenotypes()
    orphanet.parse_genes()
    orphanet.parse_epidemiology()
    
    # Check if core data is available
    if diseases_df is None or phenotypes_df is None:
        print("\n" + "=" * 80)
        print("⚠️  WARNING: CORE ORPHANET DATA MISSING!")
        print("=" * 80)
        print("\nYou need at minimum:")
        print("  - Disease inventory (diseases.xml)")
        print("  - Phenotype associations (phenotypes.xml)")
        print("\nPlease check:")
        print("  1. Internet connection")
        print("  2. Orphanet website status: https://www.orphadata.com")
        print("  3. Try again later if servers are temporarily down")
        
        response = input("\nContinue anyway? (y/n): ")
        if response.lower() != 'y':
            print("Exiting...")
            return
    
    # Download HPO
    print("\n\n📥 STEP 2/3: HPO")
    hpo = HPODownloader()
    hpo.download_all()
    
    # Download OMIM
    print("\n\n📥 STEP 3/3: OMIM")
    omim = OMIMDownloader()
    omim.download_mim_titles()
    
    print("\n\n" + "=" * 80)
    print(" " * 25 + "✅ DOWNLOAD PROCESS COMPLETE!")
    print("=" * 80)
    print("\nData saved to:")
    print("  - data/raw/orphanet/")
    print("  - data/raw/hpo/")
    print("  - data/raw/omim/")
    print("  - data/processed/  (parsed CSV files)")
    
    if diseases_df is not None and phenotypes_df is not None:
        print("\n✅ Core data successfully downloaded!")
        print(f"   - {len(diseases_df)} diseases")
        print(f"   - {len(phenotypes_df)} phenotype associations")
        print("\n🚀 You can now proceed to the next step:")
        print("   python src/data_processing/create_disease_database.py")
    else:
        print("\n⚠️  Some issues occurred during download.")
        print("   Review the messages above and retry if needed.")

if __name__ == "__main__":
    main()