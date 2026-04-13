# Test Plan - Paint Calculator

## Scope of Testing
This plan validates the paint calculation application's core business logic and browser-level workflows.

In scope:
- Paint coverage calculation for one or multiple rooms.
- Input validation for numeric and boundary values.
- UI form submission and rendering of result and error states.

## Test Strategy
1. **Unit testing (fast feedback):**
   - Validate pure business logic in `paint_calculator/calculator.py`.
   - Focus on deterministic formula correctness and input validation behavior.
2. **E2E testing (user journey):**
   - Validate full browser workflow from form input to output.
   - Cover happy path, invalid input handling, and dynamic multi-room behavior.

## Edge Cases Covered
- Zero area inputs produce zero liters.
- Negative length/width/coats are rejected.
- Non-numeric values (e.g. string/None) are rejected.
- Large area/coats values do not overflow and return correct values.
- Multiple-room aggregation sums correctly.

## Bugs Found and Fixed
1. **Business logic tightly coupled to UI concerns:**
   - Fixed by moving all calculations/validation to `paint_calculator/calculator.py`.
2. **Weak validation for invalid input values:**
   - Added explicit validation errors for `None`, strings, negative values, and invalid coat counts.
3. **Lack of automated QA coverage:**
   - Added full pytest unit suite and Playwright E2E suite.

## Assumptions
- Paint coverage is fixed at **10 m² per liter**.
- App runs locally on `http://127.0.0.1:5000` by default.
- E2E tests can auto-start app server unless an external server is provided.

## Out of Scope (Not Tested)
- Browser compatibility matrix across non-Chromium engines.
- Visual regression/screenshot diffing.
- Security and performance/load testing.
- Deployment and production infrastructure checks.
