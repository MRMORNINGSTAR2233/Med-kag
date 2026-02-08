"""
Fine-tune MedGemma for rare disease diagnosis
"""
import torch
from transformers import (
    AutoTokenizer,
    AutoModelForCausalLM,
    TrainingArguments,
    Trainer,
    DataCollatorForLanguageModeling,
)
from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training
from datasets import load_dataset
import json
from pathlib import Path
import os

class MedGemmaFineTuner:
    def __init__(
        self,
        model_name="google/medgemma-2b",  # MedGemma 2B model optimized for medical domain
        output_dir="models/fine-tuned",
        use_8bit=True
    ):
        self.model_name = model_name
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.use_8bit = use_8bit
        
        print("=" * 60)
        print(f"FINE-TUNING: {model_name}")
        print("=" * 60)
    
    def load_model_and_tokenizer(self):
        """Load base model with quantization"""
        print("\n📥 Loading model and tokenizer...")
        
        # Load tokenizer
        self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
        
        # Add padding token if needed
        if self.tokenizer.pad_token is None:
            self.tokenizer.pad_token = self.tokenizer.eos_token
            self.tokenizer.pad_token_id = self.tokenizer.eos_token_id
        
        # Load model with quantization
        if self.use_8bit:
            self.model = AutoModelForCausalLM.from_pretrained(
                self.model_name,
                load_in_8bit=True,
                device_map="auto",
                torch_dtype=torch.float16,
            )
        else:
            self.model = AutoModelForCausalLM.from_pretrained(
                self.model_name,
                device_map="auto",
                torch_dtype=torch.float16,
            )
        
        print("✅ Model loaded")
        
        # Prepare for LoRA
        if self.use_8bit:
            self.model = prepare_model_for_kbit_training(self.model)
        
        # Configure LoRA
        lora_config = LoraConfig(
            r=16,  # Rank
            lora_alpha=32,
            target_modules=["q_proj", "v_proj", "k_proj", "o_proj"],  # Attention layers
            lora_dropout=0.05,
            bias="none",
            task_type="CAUSAL_LM"
        )
        
        self.model = get_peft_model(self.model, lora_config)
        
        # Print trainable parameters
        self.model.print_trainable_parameters()
    
    def load_datasets(self):
        """Load train and validation datasets"""
        print("\n📚 Loading datasets...")
        
        # Load JSONL files
        train_path = "data/processed/train_data.jsonl"
        val_path = "data/processed/val_data.jsonl"
        
        self.train_dataset = load_dataset('json', data_files=train_path, split='train')
        self.val_dataset = load_dataset('json', data_files=val_path, split='train')
        
        print(f"  Train examples: {len(self.train_dataset)}")
        print(f"  Val examples: {len(self.val_dataset)}")
        
        # Tokenize datasets
        self.train_dataset = self.train_dataset.map(
            self.tokenize_function,
            batched=True,
            remove_columns=self.train_dataset.column_names
        )
        
        self.val_dataset = self.val_dataset.map(
            self.tokenize_function,
            batched=True,
            remove_columns=self.val_dataset.column_names
        )
        
        print("✅ Datasets tokenized")
    
    def tokenize_function(self, examples):
        """Tokenize examples for training"""
        texts = []
        
        for messages in examples['messages']:
            # Format conversation
            user_msg = messages[0]['content']
            assistant_msg = messages[1]['content']
            
            # Gemma chat template format
            text = f"<start_of_turn>user\n{user_msg}<end_of_turn>\n<start_of_turn>model\n{assistant_msg}<end_of_turn>"
            texts.append(text)
        
        # Tokenize
        tokenized = self.tokenizer(
            texts,
            truncation=True,
            max_length=2048,
            padding="max_length",
            return_tensors="pt"
        )
        
        # For causal LM, labels are the same as input_ids
        tokenized["labels"] = tokenized["input_ids"].clone()
        
        return tokenized
    
    def train(self, num_epochs=3, batch_size=4, learning_rate=2e-4):
        """Train the model"""
        print("\n🚀 Starting training...")
        
        training_args = TrainingArguments(
            output_dir=str(self.output_dir / "checkpoints"),
            num_train_epochs=num_epochs,
            per_device_train_batch_size=batch_size,
            per_device_eval_batch_size=batch_size,
            gradient_accumulation_steps=4,
            learning_rate=learning_rate,
            warmup_steps=100,
            logging_steps=10,
            save_steps=500,
            eval_steps=500,
            evaluation_strategy="steps",
            save_total_limit=3,
            load_best_model_at_end=True,
            fp16=True,
            optim="paged_adamw_8bit" if self.use_8bit else "adamw_torch",
            report_to="none",  # Disable wandb
            remove_unused_columns=False,
        )
        
        trainer = Trainer(
            model=self.model,
            args=training_args,
            train_dataset=self.train_dataset,
            eval_dataset=self.val_dataset,
            data_collator=DataCollatorForLanguageModeling(
                tokenizer=self.tokenizer,
                mlm=False
            ),
        )
        
        # Train
        print("\n" + "=" * 60)
        print("TRAINING IN PROGRESS...")
        print("=" * 60)
        
        trainer.train()
        
        print("\n✅ Training complete!")
        
        # Save final model
        final_model_path = self.output_dir / "final"
        trainer.save_model(str(final_model_path))
        self.tokenizer.save_pretrained(str(final_model_path))
        
        print(f"✅ Model saved to: {final_model_path}")
        
        return trainer

def main():
    # Initialize fine-tuner with MedGemma model
    finetuner = MedGemmaFineTuner(
        model_name="google/medgemma-2b",  # Use "google/medgemma-7b" for larger model
        output_dir="models/fine-tuned",
        use_8bit=True  # Set to False if you have enough VRAM
    )
    
    # Load model and tokenizer
    finetuner.load_model_and_tokenizer()
    
    # Load datasets
    finetuner.load_datasets()
    
    # Train
    trainer = finetuner.train(
        num_epochs=3,
        batch_size=4,  # Adjust based on your GPU
        learning_rate=2e-4
    )
    
    print("\n" + "=" * 60)
    print("✅ FINE-TUNING COMPLETE!")
    print("=" * 60)
    print("\nModel saved to: models/fine-tuned/final")
    print("\nNext steps:")
    print("1. Test the model with: python src/inference/test_model.py")
    print("2. Run evaluation with: python src/evaluation/evaluate_model.py")

if __name__ == "__main__":
    main()