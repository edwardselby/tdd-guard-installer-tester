# Quick Start: Migrate to Dynamic TDD Guard

## Three Ways to Migrate

### Option 1: Single Project Migration (Recommended for Testing)

```bash
cd /Users/paska/tdd-guard-installer-tester

# Migrate one project
./migrate-to-dynamic.sh /Users/paska/data-aggregation-microservice
```

### Option 2: All Projects at Once

```bash
cd /Users/paska/tdd-guard-installer-tester

# Migrate all three Flask projects
./migrate-all-projects.sh
```

### Option 3: Manual Migration

Follow the detailed steps in [MIGRATION_GUIDE.md](MIGRATION_GUIDE.md)

## What Gets Installed

```
your-project/
└── .claude/
    ├── settings.local.json         (updated hook command)
    └── tdd-guard/
        ├── hooks/
        │   └── tdd-guard-dynamic   (new dynamic hook)
        ├── lib/
        │   ├── phase_detector.py
        │   ├── instruction_loader.py
        │   └── event_logger.py
        ├── modules/
        │   ├── core/
        │   ├── enforcement/
        │   └── phases/
        │       ├── 01-planning/
        │       ├── 02-scaffolding/
        │       ├── 03-tdd-red/
        │       ├── 04-tdd-green/
        │       ├── 05-tdd-refactor/
        │       ├── 06-integration/
        │       ├── 07-documentation/
        │       └── 08-commit-prep/
        └── data/
            ├── .current-phase       (tracking current phase)
            └── .phase-history.jsonl (event log)
```

## Testing After Migration

### 1. Test Hook Manually

```bash
cd /Users/paska/data-aggregation-microservice

# Test the hook
./.claude/tdd-guard/hooks/tdd-guard-dynamic \
  --tool Write \
  --file "tests/test_sample.py" \
  --content "# test file"

# Check current phase
cat .claude/tdd-guard/data/.current-phase
# Should show: tdd-red/test-setup

# View generated instructions
head -30 .claude/tdd-guard/instructions.md
```

### 2. Test in Claude Code

Open the project in Claude Code and try these commands:

**Test 1: Create test file**
```
Create a new test file tests/test_users.py with Flask test client
```

Expected: Phase transitions to `tdd-red/test-setup`
You'll see: `🔄 TDD Guard: Test Setup Phase`

**Test 2: Add test assertions**
```
Add a test that posts to /users endpoint and checks 201 status
```

Expected: Phase transitions to `tdd-red/test-assertions`
You'll see: `🔄 TDD Guard: Test Assertions Phase`

**Test 3: Create route**
```
Create the route file app/routes/users.py with POST /users endpoint
```

Expected: Phase transitions to `tdd-green/routes`
You'll see: `🔄 TDD Guard: Routes Implementation Phase`

### 3. Check Event Log

```bash
# View phase transitions
cat .claude/tdd-guard/data/.phase-history.jsonl

# Pretty print with jq (if installed)
cat .claude/tdd-guard/data/.phase-history.jsonl | jq '.'
```

## Phase Transition Flow

```
planning
  ↓
scaffolding (create app structure)
  ↓
tdd-red/test-setup (create test files)
  ↓
tdd-red/test-data (add fixtures)
  ↓
tdd-red/test-assertions (write test client tests)
  ↓
tdd-green/routes (implement endpoints)
  ↓
tdd-green/models (create database models)
  ↓
tdd-green/services (add business logic)
  ↓
tdd-refactor (improve code quality)
  ↓
integration (wire everything together)
  ↓
documentation (update docs)
  ↓
commit-prep (prepare for commit)
```

## Verifying It Works

✅ **Checklist:**
- [ ] Migration script completed without errors
- [ ] `.claude/tdd-guard/lib/` contains 3 Python files
- [ ] `.claude/tdd-guard/hooks/tdd-guard-dynamic` is executable
- [ ] `.claude/tdd-guard/modules/phases/` contains 8 phase directories
- [ ] `.claude/tdd-guard/data/.current-phase` shows "planning"
- [ ] Hook test command succeeds
- [ ] `instructions.md` is generated (200+ lines)
- [ ] Phase transitions work in Claude Code

## Troubleshooting

### "Hook not found" error
```bash
chmod +x .claude/tdd-guard/hooks/tdd-guard-dynamic
```

### "Module not found" error
```bash
# Check Python library is installed
ls -la .claude/tdd-guard/lib/
# Should see: __init__.py, phase_detector.py, instruction_loader.py, event_logger.py
```

### Phase not changing
```bash
# Reset to planning phase
echo "planning" > .claude/tdd-guard/data/.current-phase

# Try manual test again
./.claude/tdd-guard/hooks/tdd-guard-dynamic \
  --tool Write --file "tests/test.py" --content "# test"
```

### Want to rollback?
```bash
# Restore backup (created during migration)
rm -rf .claude/tdd-guard
mv .claude/tdd-guard.backup.* .claude/tdd-guard

# Restore settings
mv .claude/settings.local.json.backup .claude/settings.local.json
```

## Your Three Projects

After migration, you'll have dynamic TDD Guard in:

1. **data-aggregation-microservice**
   - Location: `/Users/paska/data-aggregation-microservice`
   - Test: `cd` there and run hook test

2. **horse-racing-statistics-microservice**
   - Location: `/Users/paska/horse-racing-statistics-microservice`
   - Test: `cd` there and run hook test

3. **sports-events-microservice**
   - Location: `/Users/paska/sports-events-microservice`
   - Test: `cd` there and run hook test

## What's Different?

### Before (Static):
- Same 300-line instructions always loaded
- Generic guidance for all phases
- Potential contradictions between phases

### After (Dynamic):
- 200-530 lines loaded based on current phase
- Context-specific guidance
- No contradictions - only relevant rules
- Phase transition notifications
- Event logging for analytics

## Getting Help

- **Migration Guide:** [MIGRATION_GUIDE.md](MIGRATION_GUIDE.md)
- **System Summary:** [DYNAMIC_SYSTEM_SUMMARY.md](DYNAMIC_SYSTEM_SUMMARY.md)
- **Report Issues:** https://github.com/anthropics/claude-code/issues

## Next Steps

1. ✅ Run migration script
2. ✅ Test hook manually
3. ✅ Test in Claude Code
4. ✅ Start building a feature with TDD
5. ✅ Monitor phase transitions
6. ✅ Provide feedback on the dynamic system

Happy TDD! 🚀
