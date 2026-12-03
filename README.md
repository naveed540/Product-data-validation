# Product Data Extraction and Validation Using Python

## Project Overview

This project uses Python to retrieve product data from the DummyJSON REST API, validate individual product records, and check dataset completeness.

The objective is to ensure that extracted product data meets basic quality requirements before it is used for further analysis or downstream processing.

## Key Features

- API integration using Python Requests
- Paginated product data extraction
- API response structure validation
- Individual product record validation
- Identification of invalid records with rejection reasons
- Low-stock product identification (stock below 30)
- Duplicate product ID detection
- Missing product ID identification
- Final dataset completeness check

## Data Validation Rules

Each product is checked for:

| Field | Validation |
|---|---|
| ID | Must exist, be an integer and greater than zero |
| Title | Must exist, be a non-empty string |
| Stock | Must exist, be an integer and non-negative |

## Technologies Used

- Python
- Requests library
- REST API
- JSON
- Python data structures (Lists and Sets)
- Conditional statements and loops

## API Source

[DummyJSON Products API](https://dummyjson.com/products)

## How to Run

1. Install Python 3.
2. Install the Requests library:

   `pip install requests`

3. Run the script:

   `python product_validation.py`

## Business Relevance

In supply chain operations, inventory planning and replenishment decisions depend on accurate and complete product data.

Validating data at the point of extraction helps identify inconsistencies before they affect downstream processes.

This project demonstrates basic data extraction, validation and quality-checking concepts relevant to supply chain automation.

## Future Enhancements

- Add structured logging
- Implement automated tests
- Introduce API retry mechanisms
- Develop automated low-stock alerts

---

**Project:** Product Data Extraction and Validation

**Author:** Naveed Jan
