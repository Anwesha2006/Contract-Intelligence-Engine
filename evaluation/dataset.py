
import json
import os


INPUT_PATH = "data/cuad/CUAD_v1.json"
OUTPUT_DIR = "data/cuad/processed"


def load_cuad_dataset(file_path):

    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    return data["data"]


def process_cuad_dataset(contracts):

    evaluation_records = []
    contract_records = []

    for contract in contracts:

        contract_title = contract["title"]

        for paragraph in contract["paragraphs"]:

            context = paragraph.get("context", "")

            # Store contract text once, not once per question
            if context:
                contract_records.append({
                    "contract_title": contract_title,
                    "context": context
                })

            for qa in paragraph["qas"]:

                answers = []

                for answer in qa.get("answers", []):

                    answer_text = answer["text"]
                    answer_start = answer["answer_start"]

                    answer_end = answer_start + len(answer_text)

                    # Verify annotation against original context
                    span_valid = (
                        context[answer_start:answer_end] == answer_text
                    )

                    answers.append({
                        "text": answer_text,
                        "answer_start": answer_start,
                        "answer_end": answer_end,
                        "span_valid": span_valid
                    })

                question_id = qa["id"]

                # Extract category from question ID
                category = question_id.split("__")[-1]

                evaluation_records.append({
                    "question_id": question_id,
                    "contract_title": contract_title,
                    "category": category,
                    "question": qa["question"],
                    "answers": answers,
                    "is_impossible": qa["is_impossible"]
                })

    return contract_records, evaluation_records


def save_jsonl(records, file_path):

    with open(file_path, "w", encoding="utf-8") as file:

        for record in records:

            file.write(json.dumps(record, ensure_ascii=False) + "\n")


def main():

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    print("Loading CUAD dataset...")

    contracts = load_cuad_dataset(INPUT_PATH)

    print("Total contracts:", len(contracts))

    contract_records, evaluation_records = (
        process_cuad_dataset(contracts)
    )

    save_jsonl(
        contract_records,
        os.path.join(OUTPUT_DIR, "contracts.jsonl")
    )

    save_jsonl(
        evaluation_records,
        os.path.join(OUTPUT_DIR, "questions.jsonl")
    )

    total_questions = len(evaluation_records)

    impossible_questions = sum(
        record["is_impossible"]
        for record in evaluation_records
    )

    invalid_spans = sum(
        not answer["span_valid"]
        for record in evaluation_records
        for answer in record["answers"]
    )

    print("\nCUAD processing completed!")
    print("Contracts:", len(contract_records))
    print("Questions:", total_questions)
    print("Impossible questions:", impossible_questions)
    print("Invalid answer spans:", invalid_spans)


if __name__ == "__main__":
    main()
