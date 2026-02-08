"""
Download Orphanet rare disease database (FIXED VERSION)
"""
import requests
import xml.etree.ElementTree as ET
import pandas as pd
import json
from pathlib import Path
from tqdm import tqdm
import time

class OrphanetDownloader:
    def __init__(self, output_dir="data/raw/orphanet"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # Updated Orphanet data URLs (verified working)
        self.urls = {
            # CORE FILES (essential)
            'diseases': 'http://www.orphadata.org/data/xml/en_product1.xml',
            'phenotypes': 'http://www.orphadata.org/data/xml/en_product4.xml',
            'genes': 'http://www.orphadata.org/data/xml/en_product6.xml',
            
            # OPTIONAL FILES (nice to have, but not critical)
            'epidemiology': 'http://www.orphadata.org/data/xml/en_product9_ages.xml',
            'natural_history': 'http://www.orphadata.org/data/xml/en_product9_prev.xml',  # Alternative prevalence
        }
        
        # Mark which files are essential
        self.essential_files = ['diseases', 'phenotypes']
    
    def download_file(self, url, filename, is_essential=False):
        """Download a single file with progress bar"""
        print(f"Downloading {filename}...")
        try:
            response = requests.get(url, stream=True, timeout=30)
            response.raise_for_status()
            
            total_size = int(response.headers.get('content-length', 0))
            
            filepath = self.output_dir / filename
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
            
        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 404:
                if is_essential:
                    print(f"❌ CRITICAL ERROR: {filename} not found (404)")
                    print(f"   This file is essential. Please check Orphanet website.")
                else:
                    print(f"⚠️  {filename} not available (404) - Skipping (non-essential)")
            else:
                print(f"❌ HTTP Error downloading {filename}: {e}")
            return None
        except Exception as e:
            print(f"❌ Error downloading {filename}: {e}")
            if is_essential:
                print(f"   This is a critical file!")
            return None
    
    def download_all(self):
        """Download all Orphanet files"""
        print("=" * 60)
        print("DOWNLOADING ORPHANET DATABASE")
        print("=" * 60)
        
        downloaded = {}
        failed_essential = []
        
        for name, url in self.urls.items():
            filename = f"{name}.xml"
            is_essential = name in self.essential_files
            
            filepath = self.download_file(url, filename, is_essential=is_essential)
            
            if filepath:
                downloaded[name] = filepath
            elif is_essential:
                failed_essential.append(name)
            
            time.sleep(1)  # Be nice to the server
        
        print(f"\n✅ Downloaded {len(downloaded)}/{len(self.urls)} files")
        
        # Check if essential files were downloaded
        if failed_essential:
            print(f"\n⚠️  WARNING: Failed to download essential files: {', '.join(failed_essential)}")
            print("   The training data may be incomplete.")
        else:
            print("✅ All essential files downloaded successfully!")
        
        return downloaded
    
    def parse_diseases(self):
        """Parse disease inventory"""
        print("\nParsing disease inventory...")
        
        xml_path = self.output_dir / "diseases.xml"
        if not xml_path.exists():
            print("❌ diseases.xml not found - cannot continue")
            return None
        
        tree = ET.parse(xml_path)
        root = tree.getroot()
        
        diseases = []
        for disorder in tqdm(root.findall('.//Disorder'), desc="Parsing diseases"):
            try:
                # Basic info
                disease = {
                    'orpha_code': disorder.find('.//OrphaCode').text if disorder.find('.//OrphaCode') is not None else '',
                    'name': disorder.find('.//Name').text if disorder.find('.//Name') is not None else '',
                }
                
                # Disorder type
                disorder_type = disorder.find('.//DisorderType/Name')
                if disorder_type is not None:
                    disease['disorder_type'] = disorder_type.text
                else:
                    disease['disorder_type'] = ''
                
                # Disorder group
                disorder_group = disorder.find('.//DisorderGroup/Name')
                if disorder_group is not None:
                    disease['disorder_group'] = disorder_group.text
                else:
                    disease['disorder_group'] = ''
                
                # Expert link
                expert_link = disorder.find('.//ExpertLink')
                if expert_link is not None:
                    disease['expert_link'] = expert_link.text
                else:
                    disease['expert_link'] = f"https://www.orpha.net/consor/cgi-bin/OC_Exp.php?Expert={disease['orpha_code']}"
                
                # Synonyms
                synonym_list = disorder.find('.//SynonymList')
                if synonym_list is not None:
                    synonyms = []
                    for synonym in synonym_list.findall('.//Synonym'):
                        if synonym.text:
                            synonyms.append(synonym.text)
                    disease['synonyms'] = '; '.join(synonyms) if synonyms else ''
                else:
                    disease['synonyms'] = ''
                
                # Summary (if available)
                summary = disorder.find('.//Summary')
                if summary is not None and summary.text:
                    disease['summary'] = summary.text[:500]  # First 500 chars
                else:
                    disease['summary'] = ''
                
                diseases.append(disease)
                
            except Exception as e:
                print(f"⚠️  Error parsing disorder: {e}")
                continue
        
        df = pd.DataFrame(diseases)
        
        # Remove duplicates
        df = df.drop_duplicates(subset=['orpha_code'])
        
        output_path = self.output_dir.parent.parent / 'processed' / 'orphanet_diseases.csv'
        output_path.parent.mkdir(parents=True, exist_ok=True)
        df.to_csv(output_path, index=False)
        
        print(f"✅ Parsed {len(diseases)} diseases")
        print(f"✅ Saved to: {output_path}")
        
        return df
    
    def parse_phenotypes(self):
        """Parse disease-phenotype associations"""
        print("\nParsing phenotypes...")
        
        xml_path = self.output_dir / "phenotypes.xml"
        if not xml_path.exists():
            print("❌ phenotypes.xml not found")
            return None
        
        tree = ET.parse(xml_path)
        root = tree.getroot()
        
        phenotypes = []
        for disorder in tqdm(root.findall('.//Disorder'), desc="Parsing phenotypes"):
            try:
                orpha_code = disorder.find('.//OrphaCode').text if disorder.find('.//OrphaCode') is not None else ''
                
                hpo_list = disorder.find('.//HPODisorderAssociationList')
                if hpo_list is not None:
                    for hpo in hpo_list.findall('.//HPODisorderAssociation'):
                        hpo_elem = hpo.find('.//HPO')
                        if hpo_elem is not None:
                            hpo_id = hpo_elem.find('.//HPOId')
                            hpo_term = hpo_elem.find('.//HPOTerm')
                            
                            phenotype = {
                                'orpha_code': orpha_code,
                                'hpo_id': hpo_id.text if hpo_id is not None else '',
                                'hpo_term': hpo_term.text if hpo_term is not None else '',
                            }
                            
                            # Frequency
                            freq = hpo.find('.//HPOFrequency/Name')
                            if freq is not None:
                                phenotype['frequency'] = freq.text
                            else:
                                phenotype['frequency'] = 'Unknown'
                            
                            # Diagnostic criteria
                            diagnostic = hpo.find('.//DiagnosticCriteria')
                            if diagnostic is not None:
                                phenotype['diagnostic_criteria'] = diagnostic.text
                            else:
                                phenotype['diagnostic_criteria'] = ''
                            
                            phenotypes.append(phenotype)
                        
            except Exception as e:
                continue
        
        df = pd.DataFrame(phenotypes)
        
        # Remove duplicates
        df = df.drop_duplicates(subset=['orpha_code', 'hpo_id'])
        
        output_path = self.output_dir.parent.parent / 'processed' / 'orphanet_phenotypes.csv'
        df.to_csv(output_path, index=False)
        
        print(f"✅ Parsed {len(phenotypes)} phenotype associations")
        print(f"✅ Saved to: {output_path}")
        
        return df
    
    def parse_genes(self):
        """Parse disease-gene associations"""
        print("\nParsing gene associations...")
        
        xml_path = self.output_dir / "genes.xml"
        if not xml_path.exists():
            print("⚠️  genes.xml not found - Skipping (non-essential)")
            return None
        
        try:
            tree = ET.parse(xml_path)
            root = tree.getroot()
            
            gene_associations = []
            for disorder in tqdm(root.findall('.//Disorder'), desc="Parsing genes"):
                try:
                    orpha_code = disorder.find('.//OrphaCode').text if disorder.find('.//OrphaCode') is not None else ''
                    
                    gene_list = disorder.find('.//DisorderGeneAssociationList')
                    if gene_list is not None:
                        for gene_assoc in gene_list.findall('.//DisorderGeneAssociation'):
                            gene = gene_assoc.find('.//Gene')
                            if gene is not None:
                                association = {
                                    'orpha_code': orpha_code,
                                    'gene_symbol': gene.find('.//Symbol').text if gene.find('.//Symbol') is not None else '',
                                    'gene_name': gene.find('.//Name').text if gene.find('.//Name') is not None else '',
                                }
                                
                                # Gene type
                                gene_type = gene_assoc.find('.//DisorderGeneAssociationType/Name')
                                if gene_type is not None:
                                    association['association_type'] = gene_type.text
                                else:
                                    association['association_type'] = ''
                                
                                gene_associations.append(association)
                            
                except Exception as e:
                    continue
            
            df = pd.DataFrame(gene_associations)
            df = df.drop_duplicates()
            
            output_path = self.output_dir.parent.parent / 'processed' / 'orphanet_genes.csv'
            df.to_csv(output_path, index=False)
            
            print(f"✅ Parsed {len(gene_associations)} gene associations")
            print(f"✅ Saved to: {output_path}")
            
            return df
            
        except Exception as e:
            print(f"⚠️  Error parsing genes: {e}")
            return None
    
    def parse_epidemiology(self):
        """Parse epidemiology data (optional)"""
        print("\nParsing epidemiology...")
        
        # Try both possible files
        xml_paths = [
            self.output_dir / "epidemiology.xml",
            self.output_dir / "natural_history.xml"
        ]
        
        xml_path = None
        for path in xml_paths:
            if path.exists():
                xml_path = path
                break
        
        if xml_path is None:
            print("⚠️  No epidemiology files found - Skipping (non-essential)")
            return None
        
        try:
            tree = ET.parse(xml_path)
            root = tree.getroot()
            
            epi_data = []
            for disorder in tqdm(root.findall('.//Disorder'), desc="Parsing epidemiology"):
                try:
                    orpha_code = disorder.find('.//OrphaCode').text if disorder.find('.//OrphaCode') is not None else ''
                    
                    # Age of onset
                    onset_list = disorder.find('.//AverageAgeOfOnsetList')
                    if onset_list is not None:
                        for onset in onset_list.findall('.//AverageAgeOfOnset'):
                            onset_name = onset.find('.//Name')
                            if onset_name is not None:
                                epi_data.append({
                                    'orpha_code': orpha_code,
                                    'type': 'age_of_onset',
                                    'value': onset_name.text
                                })
                    
                    # Inheritance
                    inheritance_list = disorder.find('.//TypeOfInheritanceList')
                    if inheritance_list is not None:
                        for inheritance in inheritance_list.findall('.//TypeOfInheritance'):
                            inh_name = inheritance.find('.//Name')
                            if inh_name is not None:
                                epi_data.append({
                                    'orpha_code': orpha_code,
                                    'type': 'inheritance',
                                    'value': inh_name.text
                                })
                            
                except Exception as e:
                    continue
            
            if epi_data:
                df = pd.DataFrame(epi_data)
                output_path = self.output_dir.parent.parent / 'processed' / 'orphanet_epidemiology.csv'
                df.to_csv(output_path, index=False)
                
                print(f"✅ Parsed {len(epi_data)} epidemiology records")
                print(f"✅ Saved to: {output_path}")
                return df
            else:
                print("⚠️  No epidemiology data found")
                return None
                
        except Exception as e:
            print(f"⚠️  Error parsing epidemiology: {e}")
            return None

def main():
    downloader = OrphanetDownloader()
    
    # Download all files
    print("\n🔽 Downloading files...")
    downloaded = downloader.download_all()
    
    if not downloaded:
        print("\n❌ CRITICAL: No files downloaded. Please check your internet connection.")
        return
    
    # Parse files
    print("\n\n📊 Parsing downloaded files...")
    diseases_df = downloader.parse_diseases()
    phenotypes_df = downloader.parse_phenotypes()
    genes_df = downloader.parse_genes()
    epi_df = downloader.parse_epidemiology()
    
    print("\n" + "=" * 60)
    print("ORPHANET DOWNLOAD COMPLETE!")
    print("=" * 60)
    
    if diseases_df is not None:
        print(f"✅ Diseases: {len(diseases_df)}")
    else:
        print("❌ Diseases: FAILED")
        
    if phenotypes_df is not None:
        print(f"✅ Phenotypes: {len(phenotypes_df)}")
    else:
        print("❌ Phenotypes: FAILED")
    
    if genes_df is not None:
        print(f"✅ Genes: {len(genes_df)}")
    else:
        print("⚠️  Genes: Not available (non-essential)")
    
    if epi_df is not None:
        print(f"✅ Epidemiology: {len(epi_df)}")
    else:
        print("⚠️  Epidemiology: Not available (non-essential)")
    
    # Check if we have minimum required data
    if diseases_df is not None and phenotypes_df is not None:
        print("\n✅ SUCCESS: Core data downloaded successfully!")
        print("   You have enough data to proceed with training.")
    else:
        print("\n❌ ERROR: Core data missing!")
        print("   Please retry or check Orphanet website for updated URLs.")

if __name__ == "__main__":
    main()