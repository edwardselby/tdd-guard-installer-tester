# Enforcement Rules

## Fake Implementation Detection

### Hardcoded Return Values (BLOCK)
❌ **Never return hardcoded values matching test expectations:**
- `return "hardcoded_string"` - Literal strings
- `return 42` - Magic numbers
- `return [1, 2, 3]` - Hardcoded lists
- `return {"key": "value"}` - Hardcoded dictionaries

###  Test-Specific Logic (BLOCK)
❌ **Never add logic that only works for test values:**
- `if input == "test_value": return result`
- `if len(items) == 3: return "valid"`
- `if price == 100.0: return 80.0`

### Real Implementation Required (ENFORCE)
✅ **Always implement real business logic:**
- Works for ANY valid input, not just test data
- Generic algorithms, lookup tables, validation
- Example: `rates = {"GOLD": 0.20}; return price * (1 - rates.get(type, 0))`

## Test Duplication Prevention

❌ **Never create duplicate tests:**
- Same test logic with different names
- Copy-pasted tests with minor variations
- Tests testing the same behavior

✓ **Write unique, focused tests:**
- Each test validates distinct behavior
- Avoid redundant coverage

## Comment Violations

❌ **Never add implementation-aware comments in tests:**
- `# Will fail until implemented`
- `# TODO: Fix after implementation`
- `# This should work when route exists`

✓ **Tests should be implementation-agnostic:**
- Focus on expected behavior
- No assumptions about implementation state

## Quality Control

❌ **Never add celebration or debug spam:**
- `print("🎉 ALL TESTS PASSED!")`
- `print("DEBUG: Starting test...")`
- Excessive console output

✓ **Keep test output clean:**
- Only meaningful assertion failures
- No unnecessary debug prints
