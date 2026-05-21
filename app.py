import os
import json

from extractor.pdf_reader import extract_text_from_pdf
from extractor.text_reader import extract_text_from_txt
from extractor.field_extractor import extract_fields

from processor.validator import validate_fields
from processor.router import route_claim


FILE_PATH = "data/sample_claim.txt"


def read_document(file_path):

    extension = os.path.splitext(file_path)[1].lower()

    if extension == ".pdf":
        return extract_text_from_pdf(file_path)

    elif extension == ".txt":
        return extract_text_from_txt(file_path)

    else:
        raise Exception("Unsupported file format")


def main():

    document_text = read_document(FILE_PATH)

    extracted_fields = extract_fields(document_text)

    missing_fields = validate_fields(extracted_fields)

    recommended_route, reasoning = route_claim(
        extracted_fields,
        missing_fields
    )

    final_output = {
        "extractedFields": extracted_fields,
        "missingFields": missing_fields,
        "recommendedRoute": recommended_route,
        "reasoning": reasoning
    }

    print(json.dumps(final_output, indent=4))

    with open("output/result.json", "w") as json_file:

        json.dump(
            final_output,
            json_file,
            indent=4
        )


if __name__ == "__main__":
    main()