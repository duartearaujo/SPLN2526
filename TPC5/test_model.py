import sys
import spacy

def main():
    input = sys.argv[0] 
    if not input:
        print("Usage: python test_model.py <model_path>")
        return
    
    ner = spacy.load(input)

    text = ""

    doc = ner(text)
    for ent in doc.ents:
        print(f"ENTIDADE: {ent.text}, LABEL: {ent.label_}")

if __name__ == "__main__":
    main()