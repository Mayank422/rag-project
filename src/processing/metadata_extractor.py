import re

def extract_year(text: str):

    years = re.findall(r"(20\d{2})", text)
    if years:
        return int(years[0])
    return None


def is_company_document(text: str):
    #checking for document company related or not

    comapny_keywords = [
        "policy",
        "company",
        "employee",
        "hr",
        "human resource",
        "management",
        "compliance",
        "corporate",
        "internal"

    ]

    text_lower = text.lower()
    return any(keyword in text_lower for  keyword in comapny_keywords)


def detect_document_type(text: str):
    # detect for documnet type

    text_lower = text.lower()
    if "policy" in text_lower:
        return "policy"
    if "guideline" in text_lower:
        return "guideline"
    
    return "general"

def enrich_metadata(doc):
    '''main entry point:
    document leta h
    metadata add krta h
    updated document return karta h'''

    text = doc.page_content
    doc.metadata["year"] = extract_year(text)
    doc.metadata["is_company_data"] = is_company_document(text)
    doc.metadata["doc_type"] = detect_document_type(text)

    return doc