#!bin/bash

OUTPUT_DIR="./datasets"

convert() {
    local input_file="$1"

    if [[ ! -f "$input_file" ]]; then
        echo "Erro: O ficheiro '$input_file' não foi encontrado."
        return 1
    fi

    mkdir -p "$OUTPUT_DIR"
    spacy convert -c iob "$input_file" "$OUTPUT_DIR"
}

init() {
    spacy init config "$OUTPUT_DIR/config.cfg" --pipeline ner --lang pt
}

train() {
    local input_file_train="$1" #./datasets/train_iob.spacy
    local input_file_dev="$2" #./datasets/dev_iob.spacy

    spacy train "$OUTPUT_DIR/config.cfg" --output "$OUTPUT_DIR" --paths.train "$input_file_train" --paths.dev "$input_file_dev"
}

eval() {
    local input_file_eval="$1" #./datasets/test_iob.spacy

    spacy evaluate "$OUTPUT_DIR/model-best" "$input_file_eval"
}

test() {
    local model_path="$1" #./datasets/model-best
    
    if [[ ! -d "$model_path" ]]; then
        model_path="$OUTPUT_DIR/model-best"
    fi
    python3 ./test_model.py "$model_path"
}

case "$1" in
    convert)
        convert "$2"
        ;;
    init)
        init
        ;;
    train)
        train
        ;;
    eval)
        eval "$2"
        ;;
    test)
        test
        ;;
    *)
        echo "Usage: $0 {convert|init|train|eval|test} [args]"
        exit 1
        ;;
esac