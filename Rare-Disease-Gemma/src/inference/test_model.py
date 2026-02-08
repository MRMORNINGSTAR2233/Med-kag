"""
Test fine-tuned model inference
"""
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
from peft import PeftModel
from pathlib import Path

def load_fine_tuned_model(model_path="models/fine-tuned/final"):
    """Load the fine-tuned model"""
    print("Loading fine-tuned model...")
    
    tokenizer = AutoTokenizer.from_pretrained(model_path)
    model = AutoModelForCausalLM.from_pretrained(
        model_path,
        device_map="auto",
        torch_dtype=torch.float16,
        load_in_8bit=True
    )
    
    print("✅ Model loaded")
    return model, tokenizer

def generate_diagnosis(model, tokenizer, symptoms):
    """Generate diagnosis from symptoms"""
    
    # Format prompt
    prompt = f"""<start_of_turn>user
Patient presents with: {symptoms}. What rare disease could this be?<end_of_turn>
<start_of_turn>model
"""
    
    # Tokenize
    inputs = tokenizer(prompt, return_tensors="pt").to(model.device)
    
    # Generate
    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=512,
            temperature=0.7,
            top_p=0.9,
            do_sample=True,
            pad_token_id=tokenizer.eos_token_id
        )
    
    # Decode
    response = tokenizer.decode(outputs[0], skip_special_tokens=True)
    
    # Extract assistant response
    response = response.split("<start_of_turn>model")[-1].strip()
    
    return response

def main():
    print("=" * 60)
    print("TESTING FINE-TUNED MODEL")
    print("=" * 60)
    
    # Load model
    model, tokenizer = load_fine_tuned_model()
    
    # Test cases
    test_cases = [
        "progressive muscle weakness, difficulty walking, enlarged calves, elevated creatine kinase levels",
        "seizures, developmental delay, loss of motor skills, cherry-red spot on macula",
        "short stature, webbed neck, heart defects, delayed puberty in females",
    ]
    
    for i, symptoms in enumerate(test_cases, 1):
        print(f"\n{'=' * 60}")
        print(f"TEST CASE {i}")
        print(f"{'=' * 60}")
        print(f"\nSymptoms: {symptoms}")
        print(f"\nDiagnosis:")
        print("-" * 60)
        
        diagnosis = generate_diagnosis(model, tokenizer, symptoms)
        print(diagnosis)

if __name__ == "__main__":
    main()