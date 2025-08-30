# JMS Test Report

## Date: August 30, 2025

## Test Summary
- Total tests run: 8
- Passed: 5
- Failed: 0
- Errors: 3

## Error Details

### 1. JudgeModuleTest.test_assign_judge
- Error: `TypeError: Case() got unexpected keyword arguments: 'judge'`
- Cause: The `Case` model does not accept a `judge` argument in its constructor. Judge should be assigned after creation.

### 2. ClerkModuleTest.test_assign_defendant_lawyer
- Error: `TypeError: CaseParty() got unexpected keyword arguments: 'party_type', 'party_name', 'lawyer'`
- Cause: The `CaseParty` model does not accept these arguments in its constructor. Check model fields and update test or model.

### 3. HearingModuleTest.test_schedule_hearing
- Error: `TypeError: Case() got unexpected keyword arguments: 'judge'`
- Cause: The `Case` model does not accept a `judge` argument in its constructor. Judge should be assigned after creation.

## Recommendations
- Update the `Case` model to accept `judge` as a field, or assign judge after creating the case object.
- Update the `CaseParty` model to ensure it has `party_type`, `party_name`, and `lawyer` fields, or adjust test to match model definition.
- Rerun tests after making these fixes.

## Next Steps
- Fix model and test mismatches as described above.
- Rerun `python manage.py test core` and update this report.
