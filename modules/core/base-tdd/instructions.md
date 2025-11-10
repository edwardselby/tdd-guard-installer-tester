# Core TDD Principles

## Fundamental Red-Green-Refactor Cycle

Test-Driven Development follows a strict cycle:

1. **RED**: Write a failing test first
2. **GREEN**: Write minimal code to pass the test
3. **REFACTOR**: Improve code while keeping tests green

## Test-First Discipline

✓ **ALWAYS write the test before implementation**
- Never write production code without a failing test
- Tests define requirements and expected behavior
- Implementation responds to test demands

✗ **NEVER implement before testing**
- No "I'll test it later" mentality
- No implementation-first approaches
- No speculative features

## One Test At A Time

Write and pass ONE test before moving to the next:
- Focus on single behavior
- Small, incremental progress
- Immediate feedback loop

## Minimal Implementation

In GREEN phase, write ONLY enough code to pass current test:
- No extra features
- No premature optimization
- No "future-proofing"

## Test Quality Standards

**Good tests are:**
- Independent (no dependencies on other tests)
- Repeatable (same result every time)
- Fast (run quickly)
- Focused (test one thing)
- Clear (obvious what they test)

**Test structure:**
```python
def test_specific_behavior():
    # Arrange: Set up test data
    # Act: Execute the behavior
    # Assert: Verify the result
```

## Common TDD Violations to Avoid

❌ Writing implementation before tests
❌ Writing multiple tests at once
❌ Fake/hardcoded implementations
❌ Test-specific logic in production code
❌ Skipping tests for "simple" code
