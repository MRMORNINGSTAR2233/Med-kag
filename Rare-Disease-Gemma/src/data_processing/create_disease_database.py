"""
Combine all data sources into unified disease database
"""
import pandas as pd
from pathlib import Path
import json
from tqdm import tqdm

class DiseaseDatabaseBuilder:
    def __init__(self):
        # Path to where the processed Orphanet CSVs are located
        self.data_dir = Path("src/data_collection/data/processed")
        # Output directory for the unified database
        self.output_dir = Path("data/processed")
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
    def load_orphanet_data(self):
        """Load all Orphanet processed files"""
        print("Loading Orphanet data...")
        
        diseases = pd.read_csv(self.data_dir / "orphanet_diseases.csv")
        phenotypes = pd.read_csv(self.data_dir / "orphanet_phenotypes.csv")
        
        print(f"  ✅ Loaded {len(diseases)} diseases")
        print(f"  ✅ Loaded {len(phenotypes)} phenotype associations")
        
        return diseases, phenotypes
    
    def load_hpo_terms(self):
        """Parse HPO ontology for term definitions"""
        print("Loading HPO terms...")
        
        hpo_file = Path("data/raw/hpo/hp.obo")
        if not hpo_file.exists():
            print("  ⚠️  HPO file not found")
            return {}
        
        hpo_terms = {}
        current_term = {}
        
        with open(hpo_file, 'r') as f:
            for line in f:
                line = line.strip()
                
                if line == "[Term]":
                    if current_term and 'id' in current_term:
                        hpo_terms[current_term['id']] = current_term
                    current_term = {}
                    
                elif line.startswith("id:"):
                    current_term['id'] = line.split("id:")[1].strip()
                    
                elif line.startswith("name:"):
                    current_term['name'] = line.split("name:")[1].strip()
                    
                elif line.startswith("def:"):
                    # Extract definition text
                    def_text = line.split("def:")[1].strip()
                    current_term['definition'] = def_text.split('"')[1] if '"' in def_text else def_text
        
        # Add last term
        if current_term and 'id' in current_term:
            hpo_terms[current_term['id']] = current_term
        
        print(f"  ✅ Loaded {len(hpo_terms)} HPO terms")
        return hpo_terms
    
    def build_unified_database(self):
        """Create unified disease database"""
        print("\n" + "=" * 60)
        print("BUILDING UNIFIED DISEASE DATABASE")
        print("=" * 60)
        
        # Load all data
        diseases, phenotypes = self.load_orphanet_data()
        hpo_terms = self.load_hpo_terms()
        
        # Group phenotypes by disease
        phenotype_groups = phenotypes.groupby('orpha_code')
        
        unified_db = []
        
        for idx, disease in tqdm(diseases.iterrows(), total=len(diseases), desc="Building database"):
            orpha_code = disease['orpha_code']
            
            # Get phenotypes for this disease
            disease_phenotypes = []
            if orpha_code in phenotype_groups.groups:
                pheno_df = phenotype_groups.get_group(orpha_code)
                
                for _, pheno in pheno_df.iterrows():
                    hpo_id = pheno['hpo_id']
                    phenotype_entry = {
                        'hpo_id': hpo_id,
                        'hpo_term': pheno['hpo_term'],
                        'frequency': pheno['frequency']
                    }
                    
                    # Add definition if available
                    if hpo_id in hpo_terms and 'definition' in hpo_terms[hpo_id]:
                        phenotype_entry['definition'] = hpo_terms[hpo_id]['definition']
                    
                    disease_phenotypes.append(phenotype_entry)
            
            # Build unified record
            record = {
                'orpha_code': orpha_code,
                'disease_name': disease['name'],
                'disorder_type': disease.get('disorder_type', ''),
                'synonyms': disease.get('synonyms', ''),
                'expert_link': disease.get('expert_link', ''),
                'phenotypes': disease_phenotypes,
                'phenotype_count': len(disease_phenotypes),
            }
            
            unified_db.append(record)
        
        # Filter diseases with at least 3 phenotypes (for quality)
        unified_db = [d for d in unified_db if d['phenotype_count'] >= 3]
        
        print(f"\n✅ Built database with {len(unified_db)} diseases")
        print(f"   (Filtered to diseases with ≥3 phenotypes)")
        
        # Save as JSON
        output_path = self.output_dir / "disease_database.json"
        with open(output_path, 'w') as f:
            json.dump(unified_db, f, indent=2)
        
        print(f"✅ Saved to: {output_path}")
        
        # Also save summary CSV
        summary_df = pd.DataFrame([{
            'orpha_code': d['orpha_code'],
            'disease_name': d['disease_name'],
            'phenotype_count': d['phenotype_count'],
            'disorder_type': d['disorder_type'],
        } for d in unified_db])
        
        summary_path = self.output_dir / "disease_database_summary.csv"
        summary_df.to_csv(summary_path, index=False)
        print(f"✅ Saved summary: {summary_path}")
        
        return unified_db

def main():
    builder = DiseaseDatabaseBuilder()
    database = builder.build_unified_database()
    
    # Print statistics
    print("\n" + "=" * 60)
    print("DATABASE STATISTICS")
    print("=" * 60)
    
    total_phenotypes = sum(d['phenotype_count'] for d in database)
    avg_phenotypes = total_phenotypes / len(database)
    
    print(f"Total diseases: {len(database)}")
    print(f"Total phenotype associations: {total_phenotypes}")
    print(f"Average phenotypes per disease: {avg_phenotypes:.1f}")
    
    # Top diseases by phenotype count
    sorted_db = sorted(database, key=lambda x: x['phenotype_count'], reverse=True)
    print("\nTop 10 diseases by phenotype count:")
    for i, d in enumerate(sorted_db[:10], 1):
        print(f"  {i}. {d['disease_name']}: {d['phenotype_count']} phenotypes")

if __name__ == "__main__":
    main()