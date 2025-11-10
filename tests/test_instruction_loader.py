import pytest
import sys
from pathlib import Path

# Add lib to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent / 'lib'))

from instruction_loader import AdaptiveInstructionLoader


def test_loader_initializes():
    """Test that AdaptiveInstructionLoader can be instantiated"""
    base_path = Path(__file__).parent.parent / 'modules'
    loader = AdaptiveInstructionLoader(base_path)
    assert loader is not None


def test_loader_has_phase_limits_configured():
    """Test that loader has adaptive line limits for each phase"""
    base_path = Path(__file__).parent.parent / 'modules'
    loader = AdaptiveInstructionLoader(base_path)

    assert 'tdd-red/test-setup' in loader.PHASE_LIMITS
    assert 'tdd-green/routes' in loader.PHASE_LIMITS
    assert loader.PHASE_LIMITS['tdd-green/routes'] == 320  # Complex phase


def test_get_phase_file_maps_phase_to_filepath():
    """Test that phase names map to correct file paths"""
    base_path = Path(__file__).parent.parent / 'modules'
    loader = AdaptiveInstructionLoader(base_path)

    # Sub-phase (tdd-red/test-setup)
    file_path = loader._get_phase_file('tdd-red/test-setup')
    assert file_path == 'phases/03-tdd-red/test-setup.flask.md'

    # Regular phase (planning)
    file_path = loader._get_phase_file('planning')
    assert file_path == 'phases/01-planning/instructions.flask.md'


def test_assemble_combines_three_tiers():
    """Test that assemble combines core + phase + enforcement"""
    base_path = Path(__file__).parent.parent / 'modules'
    loader = AdaptiveInstructionLoader(base_path)

    core = "# Core TDD\nTest first"
    phase = "# Green Phase\nImplement minimal"
    enforcement = "# Enforcement\nNo fakes"

    result = loader._assemble(core, phase, enforcement)

    assert '# Core TDD' in result
    assert '# Green Phase' in result
    assert '# Enforcement' in result
    assert result.startswith('# TDD Guard Rules')
