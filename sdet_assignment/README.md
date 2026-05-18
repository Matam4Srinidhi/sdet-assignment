# SDET Assignment

## Project Setup

Install dependencies:

```bash
pip install -r requirements.txt
```

Install Playwright browsers:

```bash
playwright install
```

Run API Tests:

```bash
pytest api_tests -v
```

Run UI Tests:

```bash
pytest ui_tests -v
```

## Tech Stack

- Python
- pytest
- Playwright
- Requests

## Assignment Coverage

### API Tests
- GET posts validation
- Response validation
- Negative API test

### UI Tests
- Login
- Product listing
- Add to cart
- Checkout flow
- Negative login test
