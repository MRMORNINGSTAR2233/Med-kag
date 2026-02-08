"""
Create training dataset for fine-tuning
"""
import json
import random
from pathlib import Path
from tqdm import tqdm
import pandas as pd

class TrainingDatasetCreator:
    def __init__(self):
        self.data_dir = Path("data/processed")
        self.output_dir = Path("data/processed")
        
        # Load disease database
        with open(self.data_dir / "disease_database.json", 'r') as f:
            self.diseases = json.load(f)
        
        print(f"Loaded {len(self.diseases)} diseases")
    
    def format_phenotype_list(self, phenotypes, max_phenotypes=8):
        """Format phenotypes as natural language"""
        # Take most frequent phenotypes first
        phenos = sorted(phenotypes, key=lambda x: self._frequency_score(x['frequency']), reverse=True)
        phenos = phenos[:max_phenotypes]
        
        symptom_list = [p['hpo_term'] for p in phenos]
        
        # Create natural language list
        if len(symptom_list) == 1:
            return symptom_list[0]
        elif len(symptom_list) == 2:
            return f"{symptom_list[0]} and {symptom_list[1]}"
        else:
            return ", ".join(symptom_list[:-1]) + f", and {symptom_list[-1]}"
    
    def _frequency_score(self, freq):
        """Convert frequency text to numeric score"""
        freq_map = {
            'Very frequent': 5,
            'Frequent': 4,
            'Occasional': 3,
            'Very rare': 1,
            'Excluded': 0,
        }
        return freq_map.get(freq, 2)
    
    def create_user_query(self, disease, variant="standard"):
        """Generate user query in different formats"""
        phenotypes = disease['phenotypes']
        
        if not phenotypes:
            return None
        
        # Sample random subset of phenotypes
        min_symptoms = min(4, len(phenotypes))
        max_symptoms = min(8, len(phenotypes))
        num_symptoms = random.randint(min_symptoms, max_symptoms)
        sample_phenos = random.sample(phenotypes, num_symptoms)
        
        symptom_text = self.format_phenotype_list(sample_phenos, max_phenotypes=num_symptoms)
        
        # Different query templates
        templates = [
            f"Patient presents with: {symptom_text}. What rare disease could this be?",
            f"A patient has {symptom_text}. Please provide differential diagnosis focusing on rare diseases.",
            f"Clinical presentation includes {symptom_text}. What rare genetic disorders should be considered?",
            f"Help me diagnose a patient with the following symptoms: {symptom_text}",
            f"What rare diseases are associated with {symptom_text}?",
        ]
        
        return random.choice(templates)
    
    def create_assistant_response(self, disease):
        """Generate detailed assistant response"""
        
        # Get top phenotypes
        top_phenotypes = sorted(
            disease['phenotypes'],
            key=lambda x: self._frequency_score(x['frequency']),
            reverse=True
        )[:10]
        
        # Format phenotypes with frequencies
        phenotype_descriptions = []
        for p in top_phenotypes:
            freq = p['frequency']
            if freq and freq != 'Excluded':
                phenotype_descriptions.append(f"  - {p['hpo_term']} ({freq})")
        
        phenotypes_text = "\n".join(phenotype_descriptions) if phenotype_descriptions else "  - See clinical references for full phenotype list"
        
        # Build response
        response = f"""Based on the clinical presentation, consider:

**{disease['disease_name']}**

Orphanet Code: ORPHA{disease['orpha_code']}
Classification: {disease['disorder_type']}

Key Clinical Features:
{phenotypes_text}

Recommended Next Steps:
- Detailed clinical examination focusing on the above features
- Genetic testing if applicable (consult genetics specialist)
- Review family history for inheritance patterns
- Consider specialist consultation (medical genetics, neurology, etc.)
- Refer to Orphanet for detailed clinical description

Additional Information:
- Orphanet: {disease.get('expert_link', f'https://www.orpha.net/consor/cgi-bin/OC_Exp.php?Expert={disease["orpha_code"]}')}
"""
        
        # Add synonyms if available
        if disease.get('synonyms'):
            response += f"\nAlternative Names: {disease['synonyms']}"
        
        return response
    
    def create_training_examples(self, examples_per_disease=2):
        """Create training examples from disease database"""
        print("\n" + "=" * 60)
        print("CREATING TRAINING DATASET")
        print("=" * 60)
        
        training_data = []
        
        for disease in tqdm(self.diseases, desc="Generating examples"):
            # Skip diseases with too few phenotypes
            if disease['phenotype_count'] < 3:
                continue
            
            # Generate multiple variations per disease
            for _ in range(examples_per_disease):
                user_query = self.create_user_query(disease)
                if not user_query:
                    continue
                
                assistant_response = self.create_assistant_response(disease)
                
                example = {
                    "messages": [
                        {"role": "user", "content": user_query},
                        {"role": "assistant", "content": assistant_response}
                    ],
                    "metadata": {
                        "orpha_code": disease['orpha_code'],
                        "disease_name": disease['disease_name'],
                        "phenotype_count": disease['phenotype_count']
                    }
                }
                
                training_data.append(example)
        
        print(f"\n✅ Generated {len(training_data)} training examples")
        
        # Shuffle
        random.shuffle(training_data)
        
        # Split train/val/test
        n = len(training_data)
        train_end = int(0.8 * n)
        val_end = int(0.9 * n)
        
        train_data = training_data[:train_end]
        val_data = training_data[train_end:val_end]
        test_data = training_data[val_end:]
        
        print(f"  Train: {len(train_data)}")
        print(f"  Val: {len(val_data)}")
        print(f"  Test: {len(test_data)}")
        
        # Save datasets
        self._save_dataset(train_data, "train_data.jsonl")
        self._save_dataset(val_data, "val_data.jsonl")
        self._save_dataset(test_data, "test_data.jsonl")
        
        return train_data, val_data, test_data
    
    def _save_dataset(self, data, filename):
        """Save dataset in JSONL format"""
        output_path = self.output_dir / filename
        
        with open(output_path, 'w') as f:
            for example in data:
                f.write(json.dumps(example) + '\n')
        
        print(f"✅ Saved: {output_path}")

def main():
    creator = TrainingDatasetCreator()
    train_data, val_data, test_data = creator.create_training_examples(examples_per_disease=3)
    
    print("\n" + "=" * 60)
    print("TRAINING DATASET READY!")
    print("=" * 60)
    print("\nFiles created:")
    print("  - data/processed/train_data.jsonl")
    print("  - data/processed/val_data.jsonl")
    print("  - data/processed/test_data.jsonl")
    
    # Show example
    print("\n" + "=" * 60)
    print("EXAMPLE TRAINING SAMPLE:")
    print("=" * 60)
    example = train_data[0]
    print(f"\nUser: {example['messages'][0]['content']}")
    print(f"\nAssistant: {example['messages'][1]['content'][:500]}...")

if __name__ == "__main__":
    main()