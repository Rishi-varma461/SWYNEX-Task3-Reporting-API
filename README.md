\# SWYNEX Task 3 – Invoice Reporting API



\## 1. Project Overview

This project develops a REST API using Python and FastAPI to generate invoice summaries by customer.



The API reads validated invoice records from `validated\_invoices.csv` and provides customer-wise reporting.



\## 2. Technologies Used

\- Python 3.10.11

\- FastAPI

\- Uvicorn

\- CSV

\- Swagger UI



\## 3. Project Files

\- `reporting\_api.py` – Main API application.

\- `practice-data.csv` – Original practice input.

\- `validated\_invoices.csv` – Validated invoice records from Task 2.

\- `data-dictionary.csv` – Field descriptions.

\- `validation-template.csv` – Task 2 validation results.

\- `api-validation-evidence.csv` – Task 3 API test results.



\## 4. API Endpoints



| Method | Endpoint | Description |

|---|---|---|

| GET | `/` | Checks API status |

| GET | `/summary` | Returns all customer summaries |

| GET | `/summary/customer/{customer\_code}` | Returns an individual customer summary |



\## 5. Setup and Execution



Install required packages:



`python -m pip install fastapi uvicorn`



Run the API:



`python -m uvicorn reporting\_api:app --reload`



Open Swagger documentation:



`http://127.0.0.1:8000/docs`



\## 6. Validation Results



| Test | Expected Result | Observed Result |

|---|---|---|

| All customer summaries | HTTP 200 | PASS |

| Valid customer request | HTTP 200 | PASS |

| Invalid customer request | HTTP 404 | PASS |



All three API tests passed.



\## 7. Assumptions

\- The validated invoice CSV is available in the project folder.

\- Customer codes are compared without case sensitivity.

\- Financial calculations use Decimal arithmetic.



\## 8. Limitations

\- The API uses a local CSV file instead of a database.

\- Authentication is not implemented.

\- The API is designed for local practice and testing.



\## 9. Conclusion

The Invoice Reporting API successfully generates overall and customer-wise invoice summaries and handles invalid customer requests with appropriate error responses.

